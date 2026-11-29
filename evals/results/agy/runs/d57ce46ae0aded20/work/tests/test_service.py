import unittest

from cfgsvc import Service, load_config
from cfgsvc.loader import ConfigError


class ValidationTests(unittest.TestCase):
    def test_port_out_of_range(self):
        with self.assertRaises(ConfigError):
            load_config("port = 70000")

    def test_zero_workers_rejected(self):
        with self.assertRaises(ConfigError):
            load_config("", {"APP_WORKERS": "0"})

    def test_negative_timeout_rejected(self):
        with self.assertRaises(ConfigError):
            load_config("timeout = -1")


class ServiceTests(unittest.TestCase):
    def test_url(self):
        svc = Service(load_config("host = example.org\nport = 81"))
        self.assertEqual(svc.url, "http://example.org:81")

    def test_handle_counts_requests(self):
        svc = Service(load_config())
        svc.handle("/a")
        self.assertEqual(svc.handle("/b"), "http://localhost:8080/b")
        self.assertEqual(svc.requests, 2)

    def test_debug_output(self):
        svc = Service(load_config("debug = true"))
        self.assertTrue(svc.handle("/x").startswith("[debug] "))

    def test_describe(self):
        svc = Service(load_config("", {"APP_DEBUG": "false"}))
        self.assertEqual(svc.describe(), "http://localhost:8080 workers=2 timeout=30s debug=off")


if __name__ == "__main__":
    unittest.main()
