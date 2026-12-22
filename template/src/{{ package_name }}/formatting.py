from . import text
from .models import Link


def format_links(links: list[Link], limit: int) -> str:
    shown = links[:limit]
    lines = [f"{len(shown)} of {len(links)} links"]
    if not links:
        lines.append("No links of this kind on the page.")
    lines += text.table("Links", [link.model_dump() for link in shown])
    return "\n".join(lines)
