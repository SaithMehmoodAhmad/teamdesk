
from pydantic import BaseModel, ConfigDict, Field


class UserOut(BaseModel):
    id: int
    email: str


class ProfileOut(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    full_name: str = Field(serialization_alias="fullName")
