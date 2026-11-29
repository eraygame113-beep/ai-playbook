def choose(code, routes, fallback=None):
    normalized = code.casefold()
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if normalized.startswith(prefix.casefold()):
            return destination
    return fallback
