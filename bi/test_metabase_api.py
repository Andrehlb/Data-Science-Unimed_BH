"""Regressions for first-time setup and repeated provisioning."""
import unittest
from unittest.mock import Mock, patch

from metabase_api import Metabase


class SetupTests(unittest.TestCase):
    def test_existing_installation_skips_setup_even_with_stale_token(self):
        api = Metabase()
        api.wait = Mock()
        api.login = Mock()
        api.request = Mock(return_value={'setup-token': 'stale-token'})
        api.setup()
        api.login.assert_called_once()
        api.request.assert_not_called()

    @patch.dict('os.environ', {'MB_ADMIN_EMAIL': 'test@example.local', 'MB_ADMIN_PASSWORD': 'test-only'})
    def test_new_installation_sets_up_and_logs_in(self):
        api = Metabase()
        api.wait = Mock()
        api.login = Mock(side_effect=[RuntimeError('Metabase POST /session: HTTP 401'), None])
        api.request = Mock(side_effect=[{'setup-token': 'first-setup'}, {}])
        api.setup()
        self.assertEqual(api.login.call_count, 2)
        self.assertEqual(api.request.call_args_list[1].args[0], '/setup')

    def test_non_authentication_error_does_not_trigger_setup(self):
        api = Metabase()
        api.wait = Mock()
        api.login = Mock(side_effect=RuntimeError('HTTP 500'))
        api.request = Mock()
        with self.assertRaisesRegex(RuntimeError, 'HTTP 500'):
            api.setup()
        api.request.assert_not_called()


if __name__ == '__main__':
    unittest.main()
