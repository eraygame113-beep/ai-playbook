import math


def total_pages(total_items, per_page):
    if per_page < 1:
        raise ValueError("per_page must be at least 1")
    return max(1, math.ceil(total_items / per_page))


def visible_pages(current, last, radius=2):
    """Page numbers to show; None marks a gap ("...")."""
    if not 1 <= current <= last:
        raise ValueError("current page out of range")
    wanted = {1, last}
    wanted.update(range(current - radius, current + radius + 1))
    pages = sorted(p for p in wanted if 1 <= p <= last)
    result = []
    prev = 0
    for p in pages:
        if p - prev > 1:
            result.append(None)
        result.append(p)
        prev = p
    return result


def item_range(current, total_items, per_page):
    """1-based (first, last) item numbers on `current`; (0, 0) when empty."""
    if total_items == 0:
        return (0, 0)
    first = (current - 1) * per_page + 1
    return (first, min(total_items, current * per_page))
