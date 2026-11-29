class Service:
    """A tiny service that is configured from a validated config dict."""

    def __init__(self, config):
        self.config = dict(config)
        self.requests = 0

    @property
    def url(self):
        return "http://%s:%d" % (self.config["host"], self.config["port"])

    def handle(self, path):
        self.requests += 1
        if self.config["debug"]:
            return "[debug] %s%s (request %d)" % (self.url, path, self.requests)
        return "%s%s" % (self.url, path)

    def describe(self):
        return "%s workers=%d timeout=%gs debug=%s" % (
            self.url,
            self.config["workers"],
            self.config["timeout"],
            "on" if self.config["debug"] else "off",
        )
