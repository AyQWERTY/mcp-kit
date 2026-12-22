from .models import Link

Cell = str | float | None


def format_links(links: list[Link], limit: int) -> str:
    shown = links[:limit]
    rows = _table([link.model_dump() for link in shown])
    return "\n".join([f"{len(shown)} of {len(links)} links", *rows])


def _table(rows: list[dict[str, Cell]]) -> list[str]:
    if not rows:
        return []
    return ["\t".join(rows[0]), *("\t".join(map(_cell, row.values())) for row in rows)]


def _cell(value: Cell) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    # split() also removes tabs and line breaks, which would otherwise break the table.
    return " ".join(str(value).split())
