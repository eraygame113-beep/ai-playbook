from html import escape

from .links import page_url
from .pagination import item_range, total_pages, visible_pages


def _link(text, url, rel=None):
    rel_attr = f' rel="{rel}"' if rel else ""
    return f'<li><a href="{escape(url)}"{rel_attr}>{escape(text)}</a></li>'


def render_pager(current, total_items, per_page=10, base_url="/items",
                 params=None, radius=2, label="Pagination", per_page_param=None):
    """Return the HTML for a pagination bar, or "" if there is one page.

    If `per_page_param` is given (e.g. "size"), every link also carries that
    query parameter set to `per_page`.
    """
    last = total_pages(total_items, per_page)
    if last == 1:
        return ""

    link_params = params
    if per_page_param:
        link_params = dict(params or {})
        link_params[per_page_param] = per_page

    def url(page):
        return page_url(base_url, page, link_params)

    items = []
    if current > 1:
        items.append(_link("Previous", url(current - 1), rel="prev"))
    for page in visible_pages(current, last, radius):
        if page is None:
            items.append('<li class="gap"><span>&hellip;</span></li>')
        elif page == current:
            items.append(f'<li class="current"><span aria-current="page">{page}</span></li>')
        else:
            items.append(_link(str(page), url(page)))
    if current < last:
        items.append(_link("Next", url(current + 1), rel="next"))

    return (f'<nav aria-label="{escape(label)}"><ul class="pager">'
            + "".join(items) + "</ul></nav>")


def render_summary(current, total_items, per_page=10):
    """Return e.g. '<p class="summary">Showing 11-20 of 45</p>'."""
    if total_items == 0:
        return '<p class="summary">No results</p>'
    first, last = item_range(current, total_items, per_page)
    return f'<p class="summary">Showing {first}-{last} of {total_items}</p>'
