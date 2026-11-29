import unittest

from cfgsvc.loader import DEFAULTS, ConfigError, apply_env, load_config, parse_ini


class ParseIniTests(unittest.TestCase):
    def test_reads_values_with_types(self):
        cfg = parse_ini("port = 9000\ndebug = true\ntimeout = 1.5\nhost = example.org")
        self.assertEqual(cfg["port"], 9000)
        self.assertIs(cfg["debug"], True)
        self.assertEqual(cfg["timeout"], 1.5)
        self.assertEqual(cfg["host"], "example.org")

    def test_skips_comments_sections_and_blank_lines(self):
        cfg = parse_ini("# note\n[main]\n\n; other\nworkers = 4\n")
        self.assertEqual(cfg, {"workers": 4})

    def test_unknown_key_is_an_error(self):
        with self.assertRaises(ConfigError):
            parse_ini("colour = red")

    def test_bad_number_is_an_error(self):
        with self.assertRaises(ConfigError):
            parse_ini("port = abc")

    def test_boolean_aliases_any_case(self):
        for text, expected in [
            ("yes", True), ("YES", True), ("On", True), ("1", True),
            ("no", False), ("No", False), ("OFF", False), ("0", False),
            ("True", True), ("false", False),
        ]:
            with self.subTest(text=text):
                self.assertIs(parse_ini("debug = %s" % text)["debug"], expected)

    def test_bad_boolean_in_ini(self):
        with self.assertRaises(ConfigError):
            parse_ini("debug = maybe")


class EnvTests(unittest.TestCase):
    def test_env_overrides_and_ignores_other_variables(self):
        cfg = apply_env(dict(DEFAULTS), {"APP_PORT": "9999", "PATH": "/bin", "APP_NOPE": "1"})
        self.assertEqual(cfg["port"], 9999)
        self.assertEqual(cfg["host"], "localhost")

    def test_env_does_not_change_input(self):
        base = dict(DEFAULTS)
        apply_env(base, {"APP_WORKERS": "8"})
        self.assertEqual(base["workers"], 2)

    def test_bad_boolean_in_env(self):
        with self.assertRaises(ConfigError):
            apply_env(dict(DEFAULTS), {"APP_DEBUG": "maybe"})

    def test_boolean_aliases_in_env_any_case(self):
        for text, expected in [
            ("yes", True), ("ON", True), ("1", True), ("tRuE", True),
            ("no", False), ("Off", False), ("0", False), ("FALSE", False),
        ]:
            with self.subTest(text=text):
                cfg = apply_env(dict(DEFAULTS), {"APP_DEBUG": text})
                self.assertIs(cfg["debug"], expected)


class LoadConfigTests(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(load_config(), DEFAULTS)

    def test_order_defaults_ini_env(self):
        cfg = load_config("port = 9000\nworkers = 3", {"APP_PORT": "9100"})
        self.assertEqual(cfg["port"], 9100)
        self.assertEqual(cfg["workers"], 3)
        self.assertEqual(cfg["host"], "localhost")


if __name__ == "__main__":
    unittest.main()
