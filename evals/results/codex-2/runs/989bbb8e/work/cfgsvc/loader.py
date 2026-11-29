from .validate import ConfigError, validate

DEFAULTS = {
    "host": "localhost",
    "port": 8080,
    "debug": False,
    "timeout": 30.0,
    "workers": 2,
}

ENV_PREFIX = "APP_"


def _convert(key, raw):
    """Turn a raw string into the type of the default for `key`."""
    default = DEFAULTS[key]
    text = raw.strip()
    try:
        if isinstance(default, bool):
            boolean_values = {
                "true": True,
                "yes": True,
                "on": True,
                "1": True,
                "false": False,
                "no": False,
                "off": False,
                "0": False,
            }
            try:
                return boolean_values[text.lower()]
            except KeyError:
                raise ValueError(text)
        if isinstance(default, int):
            return int(text)
        if isinstance(default, float):
            return float(text)
    except ValueError:
        raise ConfigError("bad value for %s: %r" % (key, raw))
    return text


def parse_ini(text):
    """Read simple `key = value` lines; '#' and ';' start comments."""
    result = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0] in "#;" or line.startswith("["):
            continue
        if "=" not in line:
            raise ConfigError("bad line: %r" % line)
        key, _, value = line.partition("=")
        key = key.strip().lower()
        if key not in DEFAULTS:
            raise ConfigError("unknown setting: %s" % key)
        result[key] = _convert(key, value)
    return result


def apply_env(config, env):
    """Return a copy of config with APP_<NAME> variables applied."""
    out = dict(config)
    for name, value in env.items():
        if not name.startswith(ENV_PREFIX):
            continue
        key = name[len(ENV_PREFIX):].lower()
        if key in DEFAULTS:
            out[key] = _convert(key, value)
    return out


def load_config(ini_text="", env=None):
    """Defaults, then INI text, then environment overrides; validated."""
    config = dict(DEFAULTS)
    config.update(parse_ini(ini_text))
    config = apply_env(config, env or {})
    return validate(config)
