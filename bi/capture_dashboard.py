"""Capture the actual local Metabase UI and verify a filter changes its KPI."""
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

from create_dashboard import COLLECTION, DASHBOARD
from metabase_api import Metabase

HERE = Path(__file__).resolve().parent


def load_local_environment():
    for line in (HERE / '.env').read_text().splitlines():
        if line and not line.startswith('#'):
            key, value = line.split('=', 1)
            os.environ.setdefault(key, value)
    os.environ.setdefault('METABASE_URL', 'http://localhost:' + os.getenv('METABASE_PORT', '3000'))


def main():
    load_local_environment()
    api = Metabase()
    api.login()
    collection = next(c for c in api.request('/collection') if c['name'] == COLLECTION)
    dashboard = next(d for d in api.request('/dashboard') if d['name'] == DASHBOARD and d.get('collection_id') == collection['id'])
    target = HERE.parent / 'assets/metabase'
    target.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='chrome', headless=True)
        context = browser.new_context(viewport={'width': 1600, 'height': 1500}, device_scale_factor=1, locale='pt-BR')
        # Authenticate through a session cookie; credentials never appear in screenshots.
        context.add_cookies([{'name': 'metabase.SESSION', 'value': api.session, 'url': api.url, 'httpOnly': True, 'sameSite': 'Lax'}])
        page = context.new_page()
        # Explicitly clear remembered filter values from previous browser visits.
        page.goto(f"{api.url}/dashboard/{dashboard['id']}?ano=&marca=", wait_until='domcontentloaded')
        page.get_by_text('5.984.606,14', exact=False).first.wait_for(timeout=180000)
        page.get_by_text('Prazo médio de envio por marca', exact=True).wait_for(timeout=60000)
        page.wait_for_timeout(3000)
        page.screenshot(path=str(target / 'executive-overview.png'), full_page=True)
        # Setting a filter through the URL uses the same dashboard parameter mapping.
        page.goto(f"{api.url}/dashboard/{dashboard['id']}?ano=2009&marca=Fabrikam", wait_until='domcontentloaded')
        page.get_by_text('1.034.091,35', exact=False).first.wait_for(timeout=180000)
        page.wait_for_timeout(3000)
        page.screenshot(path=str(target / 'filtered-2009-fabrikam.png'), full_page=True)
        browser.close()
    print(json.dumps({'status': 'passed', 'browser': 'Chrome via Playwright',
        'screenshots': ['assets/metabase/executive-overview.png', 'assets/metabase/filtered-2009-fabrikam.png'],
        'filter_ui_verified': '2009 / Fabrikam profit 1.034.091,35'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
