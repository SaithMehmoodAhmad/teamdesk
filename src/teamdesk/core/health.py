# core/health.py
from fastapi import APIRouter, Response, status

router = APIRouter()

@router.get("/health/live")
async def live() -> dict[str, str]:
    return {"status": "alive"}            # process is running

@router.get("/health/ready")
async def ready(response: Response) -> dict[str, str]:
    # check real dependencies; fill in with DB and Redis pings later
    db_ok = True
    redis_ok = True
    if not (db_ok and redis_ok):
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status": "not ready"}
    return {"status": "ready"}
