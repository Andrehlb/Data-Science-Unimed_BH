import os
from pathlib import Path
import pandas as pd
import psycopg

df = pd.read_excel(Path("/datasets/AdventureWorks.xlsx"))
mapping = {
    "Data Venda": "sale_date", "Data Envio": "shipping_date",
    "ID Loja": "store_id", "ID Produto": "product_id",
    "ID Cliente": "customer_id", "No. Venda": "order_number",
    "Custo Unitário": "unit_cost", "Preço Unitário": "unit_price",
    "Quantidade": "quantity", "Valor Desconto": "discount",
    "Valor Venda": "revenue", "Produto": "product",
    "Fabricante": "manufacturer", "Marca": "brand",
    "Classe": "product_class", "Cor": "color",
}
df = df[list(mapping)].rename(columns=mapping)
for col in ("sale_date", "shipping_date"):
    df[col] = pd.to_datetime(df[col], errors="raise")
for col in ("unit_cost", "unit_price", "quantity", "discount", "revenue"):
    df[col] = pd.to_numeric(df[col], errors="raise")
if df[["sale_date", "shipping_date", "unit_cost", "quantity", "revenue"]].isna().any().any():
    raise ValueError("Missing required fields")
assert len(df) == 904, f"Unexpected row count: {len(df)}"
assert abs(df.revenue.sum() - 5984606.1426) < .01
assert abs((df.unit_cost * df.quantity).sum() - 2486783.05) < .01
with psycopg.connect(host="postgres", dbname="analytics", user="analytics",
                     password=os.environ["DB_PASSWORD"]) as conn:
    conn.execute("""
      CREATE TABLE IF NOT EXISTS sales (
        sale_date date, shipping_date date, store_id bigint, product_id bigint,
        customer_id bigint, order_number text, unit_cost numeric, unit_price numeric,
        quantity bigint, discount numeric, revenue numeric, product text,
        manufacturer text, brand text, product_class text, color text
      )
    """)
    conn.execute("TRUNCATE sales")
    with conn.cursor().copy("COPY sales FROM STDIN") as copy:
        for row in df.itertuples(index=False, name=None):
            copy.write_row(tuple(None if pd.isna(v) else v for v in row))
    conn.execute(Path("views.sql").read_text())
print(f"Loaded and validated {len(df)} records")
