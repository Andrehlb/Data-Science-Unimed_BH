"""Small standard-library client. Error output never includes request bodies."""
import json
import os
import time
import urllib.error
import urllib.request


class Metabase:
    def __init__(self):
        self.url = os.getenv('METABASE_URL', 'http://localhost:3000').rstrip('/')
        self.session = None

    def request(self, path, body=None, method=None):
        headers = {'Content-Type': 'application/json'}
        if self.session:
            headers['X-Metabase-Session'] = self.session
        req = urllib.request.Request(self.url + '/api' + path,
            data=None if body is None else json.dumps(body).encode(), headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=180) as response:
                raw = response.read()
                return json.loads(raw) if raw else None
        except urllib.error.HTTPError as exc:
            # API responses can echo connection credentials; omit their bodies.
            raise RuntimeError(f'Metabase {req.get_method()} {path}: HTTP {exc.code}') from None

    def wait(self):
        for _ in range(120):
            try:
                if self.request('/health').get('status') == 'ok':
                    return
            except (OSError, RuntimeError):
                pass
            time.sleep(3)
        raise RuntimeError('Metabase did not become healthy within six minutes')

    def login(self):
        self.session = self.request('/session', {
            'username': os.environ['MB_ADMIN_EMAIL'], 'password': os.environ['MB_ADMIN_PASSWORD']})['id']

    def setup(self):
        self.wait()
        try:
            self.login()
            return
        except RuntimeError as exc:
            if 'HTTP 401' not in str(exc):
                raise
        token = self.request('/session/properties').get('setup-token')
        if not token:
            raise RuntimeError('Existing Metabase credentials do not match local configuration')
        self.request('/setup', {
            'token': token, 'prefs': {'site_name': 'AdventureWorks Analytics', 'allow_tracking': False},
            'user': {'first_name': 'Portfolio', 'last_name': 'Analytics',
                     'email': os.environ['MB_ADMIN_EMAIL'], 'password': os.environ['MB_ADMIN_PASSWORD']}})
        self.login()

    def query(self, card_id, parameters=None):
        result = self.request(f'/card/{card_id}/query', {'parameters': parameters or []})
        if result.get('status') != 'completed':
            raise RuntimeError(f'Card {card_id} query failed')
        return result['data']['rows']
