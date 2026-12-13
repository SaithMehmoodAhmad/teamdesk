from fastapi import APIRouter       #noqa

from teamdesk.modules.auth.router import router as auth_router
from teamdesk.modules.orgs.router import router as orgs_router
from teamdesk.modules.tasks.router import router as tasks_router
from teamdesk.core.health import router as health_router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/auth", tags=["auth"])
api_router.include_router(orgs_router, prefix="/orgs", tags=["organizations"])
api_router.include_router(tasks_router, prefix="/tasks", tags=["tasks"])
api_router.include_router(health_router, tags=["health"])
