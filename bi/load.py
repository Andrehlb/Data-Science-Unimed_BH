"""Load the original workbook atomically, preserving four-decimal revenue."""
import json
import os
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import pandas as pd
import psycopg
from psycopg import sql

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'Cusro_Python_Pandas_Digital_Innovation-master/datasets/AdventureWorks.xlsx'
MAPPING = {
    'Data Venda': 'sale_date', 'Data Envio': 'shipping_date',
    'ID Loja': 'store_id', 'ID Produto': 'product_id',
    'ID Cliente': 'customer_id', 'No. Venda': 'order_number',
    'Custo Unitário': 'unit_cost', 'Preço Unitário': 'unit_price',
    'Quantidade': 'quantity', 'Valor Desconto': 'discount',
    'Valor Venda': 'revenue', 'Produto': 'product',
    'Fabricante': 'manufacturer', 'Marca': 'brand',
    'Classe': 'product_class', 'Cor': 'color',
}
EXPECTED = (904, Decimal('5984606.1426'), Decimal('2486783.05'), Decimal('3497823.0926'))
MONEY = ('unit_cost', 'unit_price', 'discount', 'revenue')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cents(value):
    return str(value.quantize(Decimal('.01'), rounding=ROUND_HALF_UP))


def prepare(path=SOURCE):
    df = pd.read_excel(path)
    require(set(df.columns) == set(MAPPING), 'Unexpected workbook columns')
    df = df[list(MAPPING)].rename(columns=MAPPING)
    require(not df.isna().any().any(), 'Missing values in source')
    require(not df.duplicated().any(), 'Duplicate source rows')
    for col in ('sale_date', 'shipping_date'):
        df[col] = pd.to_datetime(df[col], errors='raise').dt.date
    for col in MONEY:
        df[col] = df[col].map(lambda value: Decimal(str(value)))
        require(all(value.is_finite() and value >= 0 for value in df[col]), f'Invalid {col}')
    for col in ('store_id', 'product_id', 'customer_id', 'quantity'):
        values = pd.to_numeric(df[col], errors='raise')
        require(((values > 0) & (values % 1 == 0)).all(), f'Invalid {col}')
        df[col] = values.astype('int64')
    require((df.shipping_date >= df.sale_date).all(), 'Shipping precedes sale')
    require(all(df.unit_price * df.quantity - df.discount == df.revenue), 'Revenue identity failed')
    cost = sum(df.unit_cost * df.quantity)
    revenue = sum(df.revenue)
    require((len(df), revenue, cost, revenue - cost) == EXPECTED, 'Source totals differ from reference')
    return df


def connect():
    return psycopg.connect(host=os.getenv('DB_HOST', 'postgres'),
                          dbname='analytics', user='analytics', password=os.environ['DB_PASSWORD'])


def load():
    path = Path(os.getenv('DATASET_PATH', '/datasets/AdventureWorks.xlsx'))
    df = prepare(path if path.exists() else SOURCE)
    with connect() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS sales (
            sale_date date NOT NULL, shipping_date date NOT NULL CHECK (shipping_date >= sale_date),
            store_id bigint NOT NULL CHECK (store_id > 0), product_id bigint NOT NULL CHECK (product_id > 0),
            customer_id bigint NOT NULL CHECK (customer_id > 0), order_number text NOT NULL,
            unit_cost numeric(18,4) NOT NULL CHECK (unit_cost >= 0),
            unit_price numeric(18,4) NOT NULL CHECK (unit_price >= 0),
            quantity bigint NOT NULL CHECK (quantity > 0),
            discount numeric(18,4) NOT NULL CHECK (discount >= 0),
            revenue numeric(18,4) NOT NULL CHECK (revenue >= 0),
            product text NOT NULL, manufacturer text NOT NULL, brand text NOT NULL,
            product_class text NOT NULL, color text NOT NULL,
            CHECK (revenue = unit_price * quantity - discount))''')
        conn.execute('TRUNCATE sales')
        with conn.cursor().copy('COPY sales FROM STDIN') as copy:
            for row in df.itertuples(index=False, name=None):
                copy.write_row(row)
        conn.execute((HERE / 'views.sql').read_text())
        actual = conn.execute('SELECT COUNT(*), SUM(revenue), SUM(cost), SUM(profit) FROM sales_metrics').fetchone()
        require(actual == EXPECTED, 'PostgreSQL totals differ from source; transaction rolled back')
        # A dedicated read-only login is the only database identity used by Metabase.
        if not conn.execute("SELECT 1 FROM pg_roles WHERE rolname = 'analytics_reader'").fetchone():
            conn.execute('CREATE ROLE analytics_reader LOGIN')
        conn.execute(sql.SQL('ALTER ROLE analytics_reader PASSWORD {}').format(sql.Literal(os.environ['BI_READER_PASSWORD'])))
        conn.execute('REVOKE CREATE ON SCHEMA public FROM PUBLIC')
        conn.execute('GRANT CONNECT ON DATABASE analytics TO analytics_reader')
        conn.execute('GRANT USAGE ON SCHEMA public TO analytics_reader')
        conn.execute('GRANT SELECT ON ALL TABLES IN SCHEMA public TO analytics_reader')
        conn.execute('ANALYZE sales')
    print(json.dumps({'records': actual[0], 'revenue': cents(actual[1]),
                      'cost': cents(actual[2]), 'profit': cents(actual[3]), 'status': 'passed'}))


if __name__ == '__main__':
    load()
