from typing import Annotated
from pydantic import AfterValidator, BaseModel, Field

def strip_and_lower(v: str) -> str:
    return v.strip().lower()

Slug = Annotated[
    str,
    Field(min_length=3, max_length=40, pattern=r"^[a-z0-9-]+$"),
    AfterValidator(strip_and_lower),
]

Name = Annotated[str, Field(min_length=1, max_length=100)]
Priority = Annotated[int, Field(ge=1, le=5)]

class OrgCreate(BaseModel):
    name: Name
    slug: Slug
