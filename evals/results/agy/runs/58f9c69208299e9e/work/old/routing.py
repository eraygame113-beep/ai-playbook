def choose(code, routes, fallback=None):
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if code.startswith(prefix):
            return destination
    return fallback
