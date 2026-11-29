def choose(code, routes, fallback=None):
    folded_code = code.casefold()
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if folded_code.startswith(prefix.casefold()):
            return destination
    return fallback
