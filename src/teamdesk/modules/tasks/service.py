# modules/tasks/service.py   (business rules, no HTTP)
from core.errors import BusinessRuleError
from repo import TaskRepository  # noqa


class TaskService:
    def __init__(self, repo):
        self.repo = repo

    async def create(self, payload):
        if await self.repo.count_open() >= 1000:
            raise BusinessRuleError("Too many open tasks")
        return await self.repo.add(payload)
