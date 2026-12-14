"""Execute every SQL example and reconcile independent financial invariants."""
import hashlib
import json
import re
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

from load import EXPECTED, HERE, SOURCE, cents, connect, prepare, require


def main():
    df = prepare(Path('/datasets/AdventureWorks.xlsx') if Path('/datasets/AdventureWorks.xlsx').exists() else SOURCE)
    queries = re.split(r'-- name: (\w+)\n', (HERE / 'queries.sql').read_text())
    results = {}
    with connect() as conn:
        conn.execute('SET TRANSACTION READ ONLY')
        for name, query in zip(queries[1::2], queries[2::2]):
            cursor = conn.execute(query)
            names = [col.name for col in cursor.description]
            results[name] = [dict(zip(names, row)) for row in cursor.fetchall()]
        kpi = results['executive_kpis'][0]
        require(tuple(kpi[key] for key in ('records', 'revenue', 'cost', 'profit')) == EXPECTED, 'KPI mismatch')
        require(sum(r['profit'] for r in results['monthly_performance']) == EXPECTED[3], 'Monthly reconciliation')
        require(sum(r['profit'] for r in results['brand_contribution']) == EXPECTED[3], 'Brand reconciliation')
        require(sum(r['profit'] for r in results['product_brand_join']) == EXPECTED[3], 'JOIN multiplied or lost rows')
        require(sum(r['units'] for r in results['product_brand_join']) == int(df.quantity.sum()), 'JOIN units mismatch')
        require(results['cumulative_profit'][-1]['cumulative_profit'] == EXPECTED[3], 'Cumulative mismatch')
        require(results['annual_change'][0]['change_pct'] is None, 'First year must have no comparison')
        require(results['annual_change'][1]['change_pct'] == Decimal('-17.83'), 'Annual change mismatch')
        for row in results['product_ranking']:
            same = [r for r in results['product_ranking'] if r['brand'] == row['brand']]
            expected_rank = 1 + len({r['profit'] for r in same if r['profit'] > row['profit']})
            require(row['brand_rank'] == expected_rank, 'Window ranking mismatch')
        invalid = conn.execute('''SELECT COUNT(*) FROM sales
            WHERE revenue != unit_price * quantity - discount OR shipping_date < sale_date
            OR quantity <= 0 OR revenue < 0 OR unit_cost < 0''').fetchone()[0]
        require(invalid == 0, 'Invalid financial or temporal records')
        require(conn.execute('SELECT COUNT(*) FROM (SELECT DISTINCT * FROM sales) s').fetchone()[0] == 904, 'Database duplicates')
        source_rows = list(df.itertuples(index=False, name=None))
        actual_rows = conn.execute('SELECT * FROM sales').fetchall()
        require(set(source_rows) == set(actual_rows), 'Database rows differ from original workbook')
        # Check the user really lacks write privileges without changing data.
        privileges = conn.execute("SELECT has_table_privilege('analytics_reader','sales','SELECT'), has_table_privilege('analytics_reader','sales','INSERT'), has_table_privilege('analytics_reader','sales','UPDATE'), has_table_privilege('analytics_reader','sales','DELETE')").fetchone()
        require(privileges == (True, False, False, False), 'Reader permissions incorrect')
    source_path = Path('/datasets/AdventureWorks.xlsx') if Path('/datasets/AdventureWorks.xlsx').exists() else SOURCE
    print(json.dumps({'status': 'passed', 'timestamp_utc': datetime.now(timezone.utc).isoformat(),
        'source_sha256': hashlib.sha256(source_path.read_bytes()).hexdigest(), 'source_rows_equal_database': True,
        'read_only_metabase_user': True, 'sql_queries_passed': len(results), 'records': kpi['records'],
        'revenue': cents(kpi['revenue']), 'cost': cents(kpi['cost']), 'profit': cents(kpi['profit']),
        'query_results': results}, default=str, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
