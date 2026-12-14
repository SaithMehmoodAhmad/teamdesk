from typing import Annotated
from fastapi import Depends, Request
import httpx
from teamdesk.core.config import Settings, get_settings

SettingsDep = Annotated[Settings, Depends(get_settings)]


def get_http(request: Request) -> httpx.AsyncClient:
    return request.app.state.http
