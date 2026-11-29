def fit_label(text, width, *, align='right'):
    if align not in ('left', 'right'):
        raise ValueError(f"align must be 'left' or 'right', got {align!r}")
    if width <= 0:
        return ''
    if align == 'left':
        return text[:width].ljust(width)
    return text[-width:].rjust(width)
