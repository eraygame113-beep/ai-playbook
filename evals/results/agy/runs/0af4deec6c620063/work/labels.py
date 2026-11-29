def fit_label(text, width, *, align='right'):
    """Fit text to width, trimming or padding according to align."""
    if width <= 0:
        return ''
    if align == 'left':
        return text[:width].ljust(width)
    if align == 'right':
        return text[-width:].rjust(width)
    raise ValueError(f'Invalid align: {align!r}')
