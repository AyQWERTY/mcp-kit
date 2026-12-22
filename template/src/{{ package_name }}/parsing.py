from contextlib import suppress
from urllib.parse import urljoin, urlsplit

from fastmcp.exceptions import ToolError
from selectolax.lexbor import LexborHTMLParser

from .models import Kind, Link


def parse_links(html: str, page_url: str, kind: Kind) -> list[Link]:
    tree = LexborHTMLParser(html)
    # Their content is code, which must not show in the name of a link.
    tree.strip_tags(["script", "style"], recursive=True)
    base_url = page_url
    base = tree.css_first("base[href]")
    if base is not None:
        # A malformed base is ignored.
        with suppress(ValueError):
            base_url = urljoin(page_url, (base.attributes.get("href") or "").strip())
    page_host = urlsplit(page_url).hostname
    links: list[tuple[str, Link]] = []
    for node in tree.css("a[href]"):
        try:
            url = urljoin(base_url, (node.attributes.get("href") or "").strip())
            parts = urlsplit(url)
        except ValueError:
            # One malformed link must not hide the other links of the page.
            continue
        if parts.scheme in ("http", "https"):
            link_kind = "internal" if parts.hostname == page_host else "external"
            name = node.text(separator=" ", strip=True, skip_empty=True)
            links.append((link_kind, Link(name=name or None, url=url)))
    if not links:
        raise ToolError(
            f"Found no links on {page_url}. The page has none, or it changed or builds "
            "them with JavaScript, so this tool cannot read them. Do not retry."
        )
    matching = [link for link_kind, link in links if kind in ("all", link_kind)]
    if not matching:
        raise ToolError(f"{page_url} has no {kind} links. Call again with kind all.")
    return matching
