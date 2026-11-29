class ConfigError(ValueError):
    pass


def validate(config):
    """Check a finished config dict and return it, or raise ConfigError."""
    if not config["host"]:
        raise ConfigError("host must not be empty")
    if not 1 <= config["port"] <= 65535:
        raise ConfigError("port must be between 1 and 65535")
    if config["timeout"] <= 0:
        raise ConfigError("timeout must be positive")
    if config["workers"] < 1:
        raise ConfigError("workers must be at least 1")
    return config
