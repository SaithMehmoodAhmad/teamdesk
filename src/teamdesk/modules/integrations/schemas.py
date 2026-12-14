
from pydantic import BaseModel, SecretStr, Field


class ApiKeyCreate(BaseModel):
    name: str


class IntegrationConfig(BaseModel):
    provider: str
    api_key: SecretStr
