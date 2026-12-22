from typing import Literal

from pydantic import BaseModel

Kind = Literal["all", "internal", "external"]


class Link(BaseModel):
    name: str | None
    url: str
