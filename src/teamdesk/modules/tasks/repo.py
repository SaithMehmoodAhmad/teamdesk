from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from teamdesk.modules.orgs.models import Project
from teamdesk.modules.tasks.models import Task, TaskStatus
from teamdesk.modules.tasks.schemas import TaskCreate

from teamdesk.modules.projects.models import Project

from sqlalchemy.orm import joinedload


class ProjectRepository:
    def __init__(self, session):
        self.session = session

    async def list(self, org_id):
        return list(
            (await self.session.execute(
                select(Project)
                .where(Project.org_id == org_id)
                .order_by(Project.id)
            )).scalars()
        )

    async def get(self, org_id, id_):
        return (
            await self.session.execute(
                select(Project).where(
                    Project.id == id_,
                    Project.org_id == org_id,
                )
            )
        ).scalar_one_or_none()

    async def count(self, org_id):
        return (
            await self.session.execute(
                select(func.count())
                .select_from(Project)
                .where(Project.org_id == org_id)
            )
        ).scalar_one()

    def add(self, project):
        self.session.add(project)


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
    
    
    
    async def get_user_tasks(
        self,
        session: AsyncSession,
        org_id: int,
        user_id: int,
):
        stmt = (
            select(Task)
            .options(joinedload(Task.project))
            .where(
                Task.org_id == org_id,
                Task.assignee_id == user_id,
            )
            .order_by(Task.created_at.desc())
            .limit(20)
        )

        result = await session.execute(stmt)

        tasks = result.scalars().all()

        return tasks


    async def get_tasks_with_projects(
        self,
        session: AsyncSession,
        org_id: int,
    ):
        stmt = (
            select(Task)
            .options(joinedload(Task.project))
            .where(Task.org_id == org_id)
        )

        result = await session.execute(stmt)
        tasks = result.scalars().all()

        for task in tasks:
            print(task.title, task.project.name)

        return tasks
