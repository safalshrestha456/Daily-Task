# ============================================================================
# Day 25: GraphQL Schema, Types, Input Types, Queries, Mutations & Resolvers
# Library: Strawberry GraphQL (Python type-hint driven GraphQL framework)
# ============================================================================

from enum import Enum
from typing import List, Optional
import strawberry
from database import task_repo


# ============================================================================
# 1. GraphQL Enums (Restrict allowed values at schema level)
# ============================================================================

@strawberry.enum
class TaskStatusEnum(Enum):
    """Allowed workflow states for a task."""
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


@strawberry.enum
class TaskPriorityEnum(Enum):
    """Allowed priority tiers for task scheduling."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    URGENT = "URGENT"


# ============================================================================
# 2. GraphQL Output Object Types (Shapes returned to clients)
# ============================================================================

@strawberry.type
class TaskType:
    """GraphQL representation of a Task entity."""
    id: int
    title: str
    description: Optional[str]
    status: TaskStatusEnum
    priority: TaskPriorityEnum
    due_date: Optional[str]
    user_id: int
    created_at: str
    updated_at: str


@strawberry.type
class TaskStatsType:
    """Aggregated sprint statistics returned by the getTaskStats query."""
    total_tasks: int
    todo_count: int
    in_progress_count: int
    completed_count: int
    urgent_count: int
    completion_rate: float


@strawberry.type
class DeleteResultType:
    """Structured response payload returned after deleting a task."""
    success: bool
    message: str
    deleted_id: Optional[int]


# ============================================================================
# 3. GraphQL Input Types (Payloads accepted by Mutations)
# ============================================================================

@strawberry.input
class CreateTaskInput:
    """Input fields required/optional when creating a task."""
    title: str
    description: Optional[str] = None
    status: TaskStatusEnum = TaskStatusEnum.TODO
    priority: TaskPriorityEnum = TaskPriorityEnum.MEDIUM
    due_date: Optional[str] = None
    user_id: int = 1


@strawberry.input
class UpdateTaskInput:
    """Optional fields for updating an existing task."""
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatusEnum] = None
    priority: Optional[TaskPriorityEnum] = None
    due_date: Optional[str] = None


# ============================================================================
# Helper Mapper: Convert raw dict -> TaskType GraphQL object
# ============================================================================

def dict_to_task_type(data: dict) -> TaskType:
    """Convert an in-memory task dictionary into a Strawberry TaskType instance."""
    return TaskType(
        id=data["id"],
        title=data["title"],
        description=data.get("description"),
        status=TaskStatusEnum(data["status"]),
        priority=TaskPriorityEnum(data["priority"]),
        due_date=data.get("due_date"),
        user_id=data["user_id"],
        created_at=data["created_at"],
        updated_at=data["updated_at"],
    )


# ============================================================================
# 4. GraphQL Query Root & Resolvers (Read Operations)
# ============================================================================

@strawberry.type
class Query:
    """Root GraphQL Query type exposing read operations for tasks."""

    @strawberry.field(description="Fetch all tasks with optional status, priority, and keyword filters.")
    def get_tasks(
        self,
        status: Optional[TaskStatusEnum] = None,
        priority: Optional[TaskPriorityEnum] = None,
        search: Optional[str] = None,
    ) -> List[TaskType]:
        tasks = task_repo.list_all()

        # Apply optional status filter
        if status is not None:
            tasks = [t for t in tasks if t["status"] == status.value]

        # Apply optional priority filter
        if priority is not None:
            tasks = [t for t in tasks if t["priority"] == priority.value]

        # Apply case-insensitive keyword filter on title/description
        if search:
            q = search.lower().strip()
            tasks = [
                t for t in tasks
                if q in t["title"].lower() or q in (t.get("description") or "").lower()
            ]

        return [dict_to_task_type(t) for t in tasks]

    @strawberry.field(description="Fetch a single task by its integer ID.")
    def get_task_by_id(self, task_id: int) -> Optional[TaskType]:
        task = task_repo.get_by_id(task_id)
        if not task:
            return None
        return dict_to_task_type(task)

    @strawberry.field(description="Retrieve aggregate task counts and completion percentage.")
    def get_task_stats(self) -> TaskStatsType:
        stats = task_repo.get_stats()
        return TaskStatsType(**stats)


# ============================================================================
# 5. GraphQL Mutation Root & Resolvers (Write / State-Changing Operations)
# ============================================================================

@strawberry.type
class Mutation:
    """Root GraphQL Mutation type exposing create, update, and delete operations."""

    @strawberry.mutation(description="Create a new task and return the created Task object.")
    def create_task(self, input: CreateTaskInput) -> TaskType:
        # Basic domain validation before persistence
        if len(input.title.strip()) < 3:
            raise ValueError("Task title must be at least 3 characters long.")

        created = task_repo.create(
            title=input.title,
            description=input.description,
            status=input.status.value,
            priority=input.priority.value,
            due_date=input.due_date,
            user_id=input.user_id,
        )
        return dict_to_task_type(created)

    @strawberry.mutation(description="Update fields on an existing task by ID.")
    def update_task(self, task_id: int, input: UpdateTaskInput) -> Optional[TaskType]:
        updates = {
            "title": input.title,
            "description": input.description,
            "status": input.status.value if input.status is not None else None,
            "priority": input.priority.value if input.priority is not None else None,
            "due_date": input.due_date,
        }

        if input.title is not None and len(input.title.strip()) < 3:
            raise ValueError("Updated task title must be at least 3 characters long.")

        updated = task_repo.update(task_id, updates)
        if not updated:
            return None
        return dict_to_task_type(updated)

    @strawberry.mutation(description="Delete a task by ID and return deletion status.")
    def delete_task(self, task_id: int) -> DeleteResultType:
        deleted = task_repo.delete(task_id)
        if not deleted:
            return DeleteResultType(
                success=False,
                message=f"Task #{task_id} was not found.",
                deleted_id=None,
            )

        return DeleteResultType(
            success=True,
            message=f"Task #{task_id} deleted successfully.",
            deleted_id=task_id,
        )


# ============================================================================
# 6. Compiled Executable GraphQL Schema
# ============================================================================

schema = strawberry.Schema(query=Query, mutation=Mutation)
