# modules/tasks/service.py   (business rules, no HTTP)
from fastapi.params import Depends

from src.teamdesk.core.errors import BusinessRuleError, NotFoundError
from src.teamdesk.modules.tasks.repo import TaskRepository  # noqa
from teamdesk.db.session import get_session
from teamdesk.modules.tasks.schemas import TaskCreate

class TaskService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repo = TaskRepository(session)

    async def create(self, org_id: int, data: TaskCreate) -> Task:
        task = Task(org_id=org_id, **data.model_dump())
        self.repo.add(task)
        await self.session.commit()       # explicit: one place decides when to commit
        return task

    async def get(self, org_id: int, task_id: int) -> Task:
        task = await self.repo.get(org_id, task_id)
        if task is None:
            raise NotFoundError("Task not found")
        return task



async def update(self, task_id: int, changes: dict):
    task = await self.repo.get_by_id(task_id)

    if task is None:
        raise NotFoundError("Task not found")

    for field, value in changes.items():
        if value is None:
            raise ValueError(f"{field} cannot be null")

        setattr(task, field, value)

    return task



# dependency wiring
SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_task_service(session: SessionDep) -> TaskService:
    return TaskService(session)