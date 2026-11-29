import json
from urllib.parse import parse_qs, urlsplit


class Request:
    def __init__(self, method, path, params, query, body):
        self.method = method
        self.path = path
        self.params = params
        self.query = query
        self.body = body


class Router:
    """Matches method + path to a handler. Bodies and responses are JSON text."""

    def __init__(self):
        self._routes = []

    def add_route(self, method, pattern, handler):
        self._routes.append((method.upper(), pattern.strip("/").split("/"), handler))

    def handle(self, method, url, body=None):
        parts = urlsplit(url)
        query = parse_qs(parts.query)
        try:
            data = json.loads(body) if body else {}
        except ValueError:
            return self._respond(400, {"error": "invalid JSON"})

        segments = parts.path.strip("/").split("/")
        path_exists = False
        for route_method, pattern, handler in self._routes:
            params = self._match(pattern, segments)
            if params is None:
                continue
            path_exists = True
            if route_method == method.upper():
                request = Request(method.upper(), parts.path, params, query, data)
                status, payload = handler(request)
                return self._respond(status, payload)
        if path_exists:
            return self._respond(405, {"error": "method not allowed"})
        return self._respond(404, {"error": "not found"})

    @staticmethod
    def _match(pattern, segments):
        if len(pattern) != len(segments):
            return None
        params = {}
        for expected, actual in zip(pattern, segments):
            if expected.startswith("<") and expected.endswith(">"):
                params[expected[1:-1]] = actual
            elif expected != actual:
                return None
        return params

    @staticmethod
    def _respond(status, payload):
        return status, json.dumps(payload)
