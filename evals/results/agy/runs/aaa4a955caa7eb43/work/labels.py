def fit_label(text, width, *, align='right'):
    """Fit text to width, trimming or padding according to align."""
    if width <= 0:
        return ''
    if align == 'right':
        return text[-width:].rjust(width)
    if align == 'left':
        return text[:width].ljust(width)
    raise ValueError(f'Unsupported align: {align!r}')
