from typing import Annotated, Literal
from pydantic import BaseModel, EmailStr, Field, HttpUrl

class EmailChannel(BaseModel):
    kind: Literal["email"]
    address: EmailStr

class WebhookChannel(BaseModel):
    kind: Literal["webhook"]
    url: HttpUrl
    secret: str = Field(min_length=16)

class SlackChannel(BaseModel):
    kind: Literal["slack"]
    channel: str

Channel = Annotated[EmailChannel | WebhookChannel | SlackChannel, Field(discriminator="kind")]

class NotificationSettings(BaseModel):
    channels: list[Channel]
