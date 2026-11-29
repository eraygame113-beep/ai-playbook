def fit_label(text, width, *, align='right'):
    if width == 0:
        return ''
    if align == 'left':
        return text[:width].ljust(width)
    return text[-width:].rjust(width)
