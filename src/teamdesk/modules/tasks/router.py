# modules/tasks/router.py   (HTTP only)
from typing import Annotated            #noqa
from fastapi import APIRouter, Depends, status
from teamdesk.modules.tasks.schemas import TaskCreate, TaskOut,TaskUpdate
from teamdesk.modules.tasks.service import TaskService, get_task_service,update

router = APIRouter()
Service = Annotated[TaskService, Depends(get_task_service)]


@router.post("", response_model=TaskOut, status_code=201)
async def create(payload: TaskCreate, service: Service) -> TaskOut:
    return await service.create(payload)

@router.patch("/{task_id}", response_model=TaskOut)
async def update_task(
    task_id: int,
    payload: TaskUpdate,
    service: Service,
) -> TaskOut:
    changes = payload.model_dump(exclude_unset=True)

    return await service.update(task_id, changes)
