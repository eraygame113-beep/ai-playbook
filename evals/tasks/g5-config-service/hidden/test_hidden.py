import unittest

from cfgsvc.loader import ConfigError, DEFAULTS, apply_env, load_config, parse_ini


class HiddenBooleanTests(unittest.TestCase):
    def test_ini_truthy_words(self):
        for word in ["yes", "YES", "On", "1", "true", "True"]:
            self.assertIs(parse_ini("debug = %s" % word)["debug"], True, word)

    def test_ini_falsy_words(self):
        for word in ["no", "No", "OFF", "off", "0", "false", "FALSE"]:
            self.assertIs(parse_ini("debug = %s" % word)["debug"], False, word)

    def test_env_words(self):
        self.assertIs(apply_env(dict(DEFAULTS), {"APP_DEBUG": "On"})["debug"], True)
        self.assertIs(apply_env(dict(DEFAULTS), {"APP_DEBUG": " yes "})["debug"], True)
        self.assertIs(apply_env({**DEFAULTS, "debug": True}, {"APP_DEBUG": "0"})["debug"], False)
        self.assertIs(apply_env({**DEFAULTS, "debug": True}, {"APP_DEBUG": "Off"})["debug"], False)

    def test_load_config_end_to_end(self):
        self.assertIs(load_config("debug = no", {"APP_DEBUG": "YES"})["debug"], True)
        self.assertIs(load_config("debug = yes", {"APP_DEBUG": "off"})["debug"], False)

    def test_still_rejects_garbage_and_does_not_widen_numbers(self):
        with self.assertRaises(ConfigError):
            parse_ini("debug = maybe")
        with self.assertRaises(ConfigError):
            apply_env(dict(DEFAULTS), {"APP_DEBUG": "2"})
        with self.assertRaises(ConfigError):
            parse_ini("port = yes")


if __name__ == "__main__":
    unittest.main()
