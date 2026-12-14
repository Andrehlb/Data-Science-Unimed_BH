"""Check every saved question with all, single and combined dashboard filters."""
import json
from datetime import datetime, timezone
from decimal import Decimal

from create_dashboard import COLLECTION, DASHBOARD
from metabase_api import Metabase


def main():
    api = Metabase()
    api.login()
    collection = next(c for c in api.request('/collection') if c['name'] == COLLECTION)
    dashboard = next(d for d in api.request('/dashboard') if d['name'] == DASHBOARD and d.get('collection_id') == collection['id'])
    detail = api.request(f"/dashboard/{dashboard['id']}")
    cards = detail['dashcards']
    if len(cards) != 8 or len(detail['parameters']) != 2:
        raise ValueError('Expected eight cards and two filters')
    # Independently query PostgreSQL through Metabase, without using saved question SQL.
    database = next(d for d in api.request('/database')['data'] if d['name'] == 'AdventureWorks PostgreSQL')
    checks = []
    for year, brand in [(None, None), (2008, None), (2009, None), (None, 'Fabrikam'), (2009, 'Fabrikam'), (2008, 'Contoso'), (1999, None)]:
        parameters = []
        where = ' WHERE 1=1'
        if year:
            where += f' AND EXTRACT(YEAR FROM sale_date) = {year}'
        if brand:
            # Values come exclusively from the fixed cases above.
            where += f" AND brand = '{brand}'"
        benchmark = api.request('/dataset', {'database': database['id'], 'type': 'native', 'native': {
            'query': 'SELECT SUM(revenue), SUM(cost), SUM(profit), ROUND(100*SUM(profit)/NULLIF(SUM(revenue),0),2), SUM(quantity), ROUND(AVG(shipping_days),2) FROM sales_metrics' + where}})
        if benchmark.get('status') != 'completed':
            raise ValueError('Benchmark query failed')
        expected = benchmark['data']['rows'][0]
        kpis = []
        for card in cards:
            mappings = card['parameter_mappings']
            if {m['parameter_id'] for m in mappings} != {'year', 'brand'}:
                raise ValueError('Filter mapping missing')
            params = []
            for key, value, kind in [('year', year, 'number/='), ('brand', brand, 'string/=')]:
                if value is not None:
                    mapping = next(m for m in mappings if m['parameter_id'] == key)
                    params.append({'id': key, 'type': kind, 'target': mapping['target'], 'value': [value]})
            rows = api.query(card['card_id'], params)
            name = card['card']['name']
            if name in ('Receita', 'Custo', 'Lucro', 'Margem (%)'):
                index = ['Receita', 'Custo', 'Lucro', 'Margem (%)'].index(name)
                actual = rows[0][0]
                if actual is None or expected[index] is None:
                    if actual != expected[index]:
                        raise ValueError(f'Empty filter mismatch: {name}')
                elif abs(Decimal(str(actual)) - Decimal(str(expected[index]))) > Decimal('.00001'):
                    raise ValueError(f'KPI mismatch: {name}, {year}, {brand}')
                kpis.append(actual)
            elif name == 'Receita e lucro por mês':
                for offset, expected_index in [(1, 0), (2, 2)]:
                    total = sum(Decimal(str(r[offset])) for r in rows)
                    if abs(total - Decimal(str(expected[expected_index] or 0))) > Decimal('.00001'):
                        raise ValueError('Monthly chart mismatch')
            elif name == 'Lucro por marca':
                if abs(sum(Decimal(str(r[1])) for r in rows) - Decimal(str(expected[2] or 0))) > Decimal('.00001'):
                    raise ValueError('Brand chart mismatch')
            elif name == 'Volume por produto':
                if sum(r[1] for r in rows) != (expected[4] or 0):
                    raise ValueError('Product chart mismatch')
        checks.append({'year': year, 'brand': brand, 'cards_passed': 8, 'kpis': kpis})
    print(json.dumps({'status': 'passed', 'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'dashboard_id': dashboard['id'], 'card_count': 8, 'filter_count': 2,
        'filtered_card_executions': len(checks)*8, 'checks': checks}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
