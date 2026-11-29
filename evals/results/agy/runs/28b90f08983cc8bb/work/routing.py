def choose(code, routes, fallback=None):
    code_cf = code.casefold()
    for prefix, destination in sorted(routes, key=lambda route: -len(route[0])):
        if code_cf.startswith(prefix.casefold()):
            return destination
    return fallback
