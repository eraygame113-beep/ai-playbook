def contains(start, end, day, *, inclusive_end=False):
    if inclusive_end:
        return start <= day <= end
    return start <= day < end
