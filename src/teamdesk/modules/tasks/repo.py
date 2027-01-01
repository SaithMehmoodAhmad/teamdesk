from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from teamdesk.modules.tasks.models import Task, TaskStatus
from teamdesk.modules.tasks.schemas import TaskCreate



class TaskRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, org_id: int, task_id: int) -> Task | None:
        # ALWAYS filter by org_id: tenant isolation starts in the repository
        stmt = select(Task).where(Task.id == task_id, Task.org_id == org_id)
        return (await self.session.execute(stmt)).scalar_one_or_none()

    async def list(
        self, org_id: int, *, status: TaskStatus | None, limit: int
    ) -> list[Task]:
        stmt = (
            select(Task)
            .where(Task.org_id == org_id)
            .order_by(Task.id.desc())
            .limit(limit)
        )
        if status:
            stmt = stmt.where(Task.status == status)
        return list((await self.session.execute(stmt)).scalars())

    def add(self, task: Task) -> None:
        self.session.add(task)

