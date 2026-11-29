def choose(code, routes, fallback=None):
    folded = code.casefold()
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if folded.startswith(prefix.casefold()):
            return destination
    return fallback
