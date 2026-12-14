"""Source reconciliation and rejection of malformed financial inputs."""
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import pandas as pd

from load import EXPECTED, SOURCE, prepare


class SourceTests(unittest.TestCase):
    def test_financial_reconciliation(self):
        df = prepare()
        revenue = sum(df.revenue)
        cost = sum(df.unit_cost * df.quantity)
        self.assertEqual((len(df), revenue, cost, revenue - cost), EXPECTED)
        self.assertEqual(df.sale_date.min().isoformat(), '2008-01-02')
        self.assertEqual(df.sale_date.max().isoformat(), '2009-12-31')
        self.assertEqual(round(100 * (revenue - cost) / revenue, 2), Decimal('58.45'))

    def check_bad_source(self, mutate, message):
        df = pd.read_excel(SOURCE)
        df = mutate(df)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'invalid.xlsx'
            df.to_excel(path, index=False)
            with self.assertRaisesRegex(ValueError, message):
                prepare(path)

    def test_missing_required_value(self):
        self.check_bad_source(lambda df: df.assign(**{'Marca': None}), 'Missing values')

    def test_duplicate_rows(self):
        self.check_bad_source(lambda df: pd.concat([df, df.iloc[[0]]]), 'Duplicate source')

    def test_shipping_precedes_sale(self):
        def mutate(df):
            df.loc[0, 'Data Envio'] = df.loc[0, 'Data Venda'] - pd.Timedelta(days=1)
            return df
        self.check_bad_source(mutate, 'Shipping precedes')

    def test_fractional_quantity(self):
        self.check_bad_source(lambda df: df.assign(Quantidade=df.Quantidade + .5), 'Invalid quantity')

    def test_revenue_identity(self):
        self.check_bad_source(lambda df: df.assign(**{'Valor Venda': df['Valor Venda'] + 1}), 'Revenue identity')

    def test_reference_totals_even_when_identity_holds(self):
        def mutate(df):
            df.loc[0, 'Valor Desconto'] += 1
            df.loc[0, 'Valor Venda'] -= 1
            return df
        self.check_bad_source(mutate, 'Source totals differ')


if __name__ == '__main__':
    unittest.main()
