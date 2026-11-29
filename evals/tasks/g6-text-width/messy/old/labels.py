def fit_label(text, width, *, align='right'):
    return text[-width:].rjust(width)
