
from sqlalchemy.ext.asyncio import AsyncSession

from teamdesk.core.errors import NotFoundError, BusinessRuleError
from teamdesk.modules.tasks.models import Task,ProjectRepository
from teamdesk.modules.tasks.repo import TaskRepository
from teamdesk.modules.tasks.schemas import TaskCreate

from teamdesk.modules.projects.models import Project



class TaskService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repo = TaskRepository(session)

    async def create(self, org_id: int, data: TaskCreate) -> Task:
        task = Task(
            org_id=org_id,
            **data.model_dump(),
        )

        self.repo.add(task)
        await self.session.commit()
        await self.session.refresh(task)

        return task

    async def get(self, org_id: int, task_id: int) -> Task:
        task = await self.repo.get(org_id, task_id)

        if task is None:
            raise NotFoundError("Task not found")

        return task

    async def update(
        self,
        org_id: int,
        task_id: int,
        changes: dict,
    ) -> Task:
        task = await self.repo.get(org_id, task_id)

        if task is None:
            raise NotFoundError("Task not found")

        allowed_fields = {"title", "description", "status"}

        for field, value in changes.items():
            if field not in allowed_fields:
                raise ValueError(f"Cannot update field: {field}")

            if value is None:
                raise ValueError(f"{field} cannot be null")

            setattr(task, field, value)

        await self.session.commit()
        await self.session.refresh(task)

        return task


class ProjectService:
    def __init__(self, session):
        self.session = session
        self.repo = ProjectRepository(session)

    async def create(self, org_id, data):
        if await self.repo.count(org_id) >= 50:
            raise BusinessRuleError(
                "Project limit (50) reached for this organization"
            )

        project = Project(org_id=org_id, name=data.name)

        self.repo.add(project)
        await self.session.commit()

        return project  