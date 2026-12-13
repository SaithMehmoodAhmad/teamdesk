from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from teamdesk.modules.tasks.models import Task
from teamdesk.modules.tasks.schemas import TaskCreate


class TaskRepository:
    def __init__(self, session): self.session = session
    async def count_open(self) -> int:
        stmt = select(func.count()).select_from(Task).where(Task.done.is_(False))
        return (await self.session.execute(stmt)).scalar_one()
    async def add(self, payload):
        task = Task(**payload.model_dump())
        self.session.add(task)
        await self.session.flush()
        return task