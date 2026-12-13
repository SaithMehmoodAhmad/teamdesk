# modules/tasks/router.py   (HTTP only)
from typing import Annotated            #noqa
from fastapi import APIRouter, Depends, status
from teamdesk.modules.tasks.schemas import TaskCreate, TaskOut
from teamdesk.modules.tasks.service import TaskService, get_task_service

router = APIRouter()
Service = Annotated[TaskService, Depends(get_task_service)]


@router.post("", response_model=TaskOut, status_code=201)
async def create(payload: TaskCreate, service: Service) -> TaskOut:
    return await service.create(payload)