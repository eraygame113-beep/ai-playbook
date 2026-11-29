from urllib.parse import urlencode


def page_url(base_url, page, params=None):
    """Build a URL for `page`, keeping any extra query parameters."""
    query = dict(params or {})
    query["page"] = page
    sep = "&" if "?" in base_url else "?"
    return base_url + sep + urlencode(query)
