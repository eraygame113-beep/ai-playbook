def choose(code, routes, fallback=None):
    normalized_code = code.casefold()
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if normalized_code.startswith(prefix.casefold()):
            return destination
    return fallback
