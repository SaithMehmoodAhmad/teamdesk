from pydantic import BaseModel, ConfigDict, Field
from typing import Annotated, Literal



class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    full_name: str | None = None


# FastAPI response_model=UserOut filters out hashed_password automatically


class ProfileOut(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    full_name: str = Field(serialization_alias="fullName")

class Card(BaseModel):
    type: Literal["card"]
    last4: Annotated[str, Field(pattern=r"^\d{4}$")]
    brand: str


class Bank(BaseModel):
    type: Literal["bank"]
    iban: str


class Wallet(BaseModel):
    type: Literal["wallet"]
    provider: Literal["apple_pay", "google_pay"]


PaymentMethod = Annotated[
    Card | Bank | Wallet,
    Field(discriminator="type"),
]