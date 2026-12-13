from fastapi.testclient import TestClient
from teamdesk.main import create_app
from teamdesk.core.config import Settings, get_settings

def test_info_in_test_env():
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: Settings(environment="test")
    client = TestClient(app)
    r = client.get("/api/v1/info")
    assert r.json()["env"] == "test"
