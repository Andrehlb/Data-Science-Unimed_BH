"""Provision one collection, a read-only connection and an executive dashboard."""
import json
import os
import time
import uuid

from metabase_api import Metabase

COLLECTION = 'AdventureWorks | Analytics'
DASHBOARD = 'AdventureWorks | Visão executiva'
PARAMS = [
    {'id': 'year', 'name': 'Ano', 'slug': 'ano', 'type': 'number/='},
    {'id': 'brand', 'name': 'Marca', 'slug': 'marca', 'type': 'string/=',
     'values_source_type': 'static-list', 'values_source_config': {'values': ['Adventure Works', 'Contoso', 'Fabrikam']}},
]
WHERE = " FROM sales_metrics WHERE 1=1 [[AND EXTRACT(YEAR FROM sale_date) = {{year}}]] [[AND brand = {{brand}}]] "
SPECS = [
    ('Receita', 'SELECT SUM(revenue) AS revenue' + WHERE, 'scalar', 'revenue'),
    ('Custo', 'SELECT SUM(cost) AS cost' + WHERE, 'scalar', 'cost'),
    ('Lucro', 'SELECT SUM(profit) AS profit' + WHERE, 'scalar', 'profit'),
    ('Margem (%)', 'SELECT ROUND(100*SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin' + WHERE, 'scalar', 'margin'),
    ('Receita e lucro por mês', "SELECT date_trunc('month',sale_date)::date AS month, SUM(revenue) AS revenue, SUM(profit) AS profit" + WHERE + 'GROUP BY 1 ORDER BY 1', 'line', ['revenue', 'profit']),
    ('Lucro por marca', 'SELECT brand, SUM(profit) AS profit' + WHERE + 'GROUP BY 1 ORDER BY 2 DESC', 'bar', ['profit']),
    ('Volume por produto', 'SELECT product, SUM(quantity) AS units' + WHERE + 'GROUP BY 1 ORDER BY 2 DESC', 'row', ['units']),
    ('Prazo médio de envio por marca', 'SELECT brand, ROUND(AVG(shipping_days),2) AS days' + WHERE + 'GROUP BY 1 ORDER BY 2', 'bar', ['days']),
]


def tags():
    return {key: {'id': str(uuid.uuid5(uuid.NAMESPACE_URL, 'unimed-bi/' + key)),
                  'name': key, 'display-name': name, 'type': kind, 'required': False}
            for key, name, kind in [('year', 'Ano', 'number'), ('brand', 'Marca', 'text')]}


def main():
    api = Metabase()
    api.setup()
    collections = api.request('/collection')
    matches = [c for c in collections if c['name'] == COLLECTION]
    collection = matches[0] if matches else api.request('/collection', {'name': COLLECTION, 'color': '#164B68', 'description': 'AdventureWorks educational sales analytics'})
    databases = api.request('/database')['data']
    matches = [d for d in databases if d['name'] == 'AdventureWorks PostgreSQL']
    database = matches[0] if matches else api.request('/database', {
        'name': 'AdventureWorks PostgreSQL', 'engine': 'postgres',
        'details': {'host': 'postgres', 'port': 5432, 'dbname': 'analytics',
                    'user': 'analytics_reader', 'password': os.environ['BI_READER_PASSWORD'], 'ssl': False},
        'is_full_sync': True, 'is_on_demand': False})
    api.request(f"/database/{database['id']}/sync_schema", {}, 'POST')
    dashboards = api.request('/dashboard')
    matches = [d for d in dashboards if d['name'] == DASHBOARD and d.get('collection_id') == collection['id']]
    dashboard = matches[0] if matches else api.request('/dashboard', {'name': DASHBOARD, 'collection_id': collection['id'],
        'description': 'Vendas de 2008–2009 | 904 registros na base completa. Valores na unidade monetária original. Use Ano e Marca para explorar desempenho e logística.'})
    existing = api.request(f"/collection/{collection['id']}/items?models=card")['data']
    cards = []
    for i, (name, query, display, metrics) in enumerate(SPECS):
        settings = {'column_settings': {json.dumps(['name', metrics], separators=(',', ':')): {
            'number_style': 'decimal', 'decimals': 2, 'number_separators': ',.'}}} if display == 'scalar' else {}
        if display != 'scalar':
            settings = {'graph.dimensions': ['month' if i == 4 else 'product' if i == 6 else 'brand'],
                        'graph.metrics': metrics, 'graph.colors': ['#164B68', '#1E9B85'],
                        'graph.show_values': i != 4, 'graph.y_axis.title_text': 'Unidades' if i == 6 else 'Dias' if i == 7 else 'Valor',
                        'graph.x_axis.title_enabled': False}
            if i in (5, 6):
                settings['graph.x_axis.axis_enabled'] = True
        body = {'name': name, 'display': display, 'collection_id': collection['id'],
                'dataset_query': {'database': database['id'], 'type': 'native', 'native': {'query': query, 'template-tags': tags()}},
                'visualization_settings': settings, 'description': 'Base educacional original; filtros de ano e marca aplicados antes das agregações.'}
        matches = [c for c in existing if c['name'] == name]
        card = api.request(f"/card/{matches[0]['id']}", body, 'PUT') if matches else api.request('/card', body)
        api.query(card['id'])
        row, col, width, height = (0, i * 6, 6, 3) if i < 4 else (3 + (i-4)//2*7, (i-4)%2*12, 12, 7)
        cards.append({'id': -(i+1), 'card_id': card['id'], 'row': row, 'col': col,
                      'size_x': width, 'size_y': height, 'visualization_settings': {},
                      'parameter_mappings': [{'parameter_id': p['id'], 'card_id': card['id'],
                                              'target': ['variable', ['template-tag', p['id']]]} for p in PARAMS]})
    api.request(f"/dashboard/{dashboard['id']}", {'parameters': PARAMS, 'dashcards': cards, 'width': 'full'}, 'PUT')
    print(json.dumps({'dashboard_id': dashboard['id'], 'cards': len(cards), 'filters': ['Ano', 'Marca'],
                      'url': f"http://localhost:{os.getenv('METABASE_PORT', '3000')}/dashboard/{dashboard['id']}"}))


if __name__ == '__main__':
    main()
