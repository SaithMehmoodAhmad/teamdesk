# modules/tasks/service.py   (business rules, no HTTP)
from src.teamdesk.core.errors import BusinessRuleError, NotFoundError
from src.teamdesk.modules.tasks.repo import TaskRepository  # noqa


class TaskService:
    def __init__(self, repo):
        self.repo = repo

    async def create(self, payload):
        if await self.repo.count_open() >= 1000:
            raise BusinessRuleError("Too many open tasks")
        return await self.repo.add(payload)


async def update(self, task_id: int, changes: dict):
    task = await self.repo.get_by_id(task_id)

    if task is None:
        raise NotFoundError("Task not found")

    for field, value in changes.items():
        if value is None:
            raise ValueError(f"{field} cannot be null")

        setattr(task, field, value)

    return task