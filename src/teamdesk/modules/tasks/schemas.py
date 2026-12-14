from datetime import date, datetime, timezone

from pydantic import (
    BaseModel,
    ConfigDict,
    computed_field,
    field_validator,
    model_validator,
    TypeVar,
    Generic,
)


class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str | None = None
    timezone: str | None = None
    # note: no "role" or "is_admin" here on purpose


class TaskCreate(BaseModel):
    title: str
    start: date | None = None
    due: date | None = None

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("title cannot be blank")
        return v

    @model_validator(mode="after")
    def due_after_start(self) -> "TaskCreate":
        if self.start and self.due and self.due < self.start:
            raise ValueError("due must be on or after start")
        return self


class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    due: datetime | None
    done: bool

    @computed_field
    @property
    def overdue(self) -> bool:
        return bool(
            self.due and not self.done and self.due < datetime.now(timezone.utc)
        )


T = TypeVar("T")        #type:ignore    

class Page(BaseModel, Generic[T]):      #type:ignore
    items: list[T]      #type:ignore
    total: int
    limit: int
    offset: int


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str | None = None
    done: bool | None = None
