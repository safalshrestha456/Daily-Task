# ============================================================================
# Day 25: In-Memory Task Repository for GraphQL API
# Topic: Backend Data Layer shared by GraphQL Queries and Mutations
# ============================================================================

from datetime import datetime
from typing import Dict, List, Optional

# Seed dataset representing tasks in our Full Stack Task Management curriculum
INITIAL_TASKS: List[Dict] = [
    {
        "id": 1,
        "title": "Design GraphQL Schema and Object Types",
        "description": "Define TaskType, TaskStatusEnum, and TaskPriorityEnum using Strawberry.",
        "status": "COMPLETED",
        "priority": "HIGH",
        "due_date": "2026-11-28",
        "user_id": 1,
        "created_at": "2026-11-25T09:00:00Z",
        "updated_at": "2026-11-25T11:30:00Z",
    },
    {
        "id": 2,
        "title": "Implement GraphQL Query Resolvers",
        "description": "Build resolvers for getTasks (with filters), getTaskById, and getTaskStats.",
        "status": "IN_PROGRESS",
        "priority": "HIGH",
        "due_date": "2026-11-29",
        "user_id": 1,
        "created_at": "2026-11-25T10:00:00Z",
        "updated_at": "2026-11-25T10:00:00Z",
    },
    {
        "id": 3,
        "title": "Implement GraphQL Mutation Resolvers",
        "description": "Add createTask, updateTask, and deleteTask mutations using Input types.",
        "status": "TODO",
        "priority": "URGENT",
        "due_date": "2026-11-30",
        "user_id": 1,
        "created_at": "2026-11-25T10:15:00Z",
        "updated_at": "2026-11-25T10:15:00Z",
    },
    {
        "id": 4,
        "title": "Connect PostgreSQL with SQLAlchemy ORM",
        "description": "Replace in-memory repository with persistent PostgreSQL database tables.",
        "status": "TODO",
        "priority": "MEDIUM",
        "due_date": "2026-12-03",
        "user_id": 2,
        "created_at": "2026-11-25T10:45:00Z",
        "updated_at": "2026-11-25T10:45:00Z",
    },
]


class TaskRepository:
    """
    In-memory repository managing CRUD operations for tasks.
    Encapsulates storage logic so GraphQL resolvers remain clean and modular.
    """

    def __init__(self):
        # Store shallow copies of initial tasks so resets remain clean
        self._tasks: List[Dict] = [task.copy() for task in INITIAL_TASKS]
        self._next_id: int = max(task["id"] for task in self._tasks) + 1

    def list_all(self) -> List[Dict]:
        """Return all tasks currently stored in memory."""
        return self._tasks

    def get_by_id(self, task_id: int) -> Optional[Dict]:
        """Look up a single task by integer ID, returning None if not found."""
        for task in self._tasks:
            if task["id"] == task_id:
                return task
        return None

    def create(
        self,
        title: str,
        description: Optional[str],
        status: str,
        priority: str,
        due_date: Optional[str],
        user_id: int,
    ) -> Dict:
        """Insert a new task record with auto-incremented ID and UTC-like ISO timestamps."""
        now = datetime.now().isoformat() + "Z"
        new_task = {
            "id": self._next_id,
            "title": title.strip(),
            "description": description.strip() if description else None,
            "status": status,
            "priority": priority,
            "due_date": due_date,
            "user_id": user_id,
            "created_at": now,
            "updated_at": now,
        }
        self._next_id += 1
        self._tasks.append(new_task)
        return new_task

    def update(self, task_id: int, updates: Dict) -> Optional[Dict]:
        """Apply partial field updates to an existing task and refresh updated_at."""
        task = self.get_by_id(task_id)
        if not task:
            return None

        # Only apply fields that were explicitly provided (non-None)
        for key, value in updates.items():
            if value is not None:
                task[key] = value.strip() if isinstance(value, str) else value

        task["updated_at"] = datetime.now().isoformat() + "Z"
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by ID; returns True if deleted, False if missing."""
        task = self.get_by_id(task_id)
        if not task:
            return False
        self._tasks.remove(task)
        return True

    def get_stats(self) -> Dict:
        """Compute aggregate sprint counts and completion rate across all tasks."""
        total = len(self._tasks)
        todo = sum(1 for t in self._tasks if t["status"] == "TODO")
        in_progress = sum(1 for t in self._tasks if t["status"] == "IN_PROGRESS")
        completed = sum(1 for t in self._tasks if t["status"] == "COMPLETED")
        urgent = sum(1 for t in self._tasks if t["priority"] == "URGENT")
        completion_rate = round((completed / total) * 100, 2) if total > 0 else 0.0

        return {
            "total_tasks": total,
            "todo_count": todo,
            "in_progress_count": in_progress,
            "completed_count": completed,
            "urgent_count": urgent,
            "completion_rate": completion_rate,
        }


# Shared repository instance consumed by GraphQL resolvers
task_repo = TaskRepository()
