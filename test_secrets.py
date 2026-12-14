
from teamdesk.modules.integrations.schemas import IntegrationConfig
from teamdesk.modules.users.schemas import ProfileOut, UserOut


# Test SecretStr
cfg = IntegrationConfig(
    provider="stripe",
    api_key="sk_live_123"
)

print(cfg)
print(cfg.api_key.get_secret_value())


# Test UserOut
user = UserOut(
    id=1,
    email="ahmed@example.com"
)

print(user.model_dump())


# Test serialization alias
profile = ProfileOut(full_name="Ahmed Ahmad")

print(profile.model_dump(by_alias=True))
