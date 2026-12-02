# ============================================================================
# Day 24: In-Memory Task Database Repository
# ============================================================================

from typing import List, Dict, Optional
from datetime import datetime

INITIAL_TASKS: List[Dict] = [
    {
        "id": 1,
        "title": "Configure React Router SPA and Navigation",
        "description": "Establish client routing, dynamic route params (/products/:id), and protected routes.",
        "status": "COMPLETED",
        "priority": "HIGH",
        "due_date": "2026-11-20",
        "user_id": 1,
        "created_at": "2026-11-16T09:00:00Z",
        "updated_at": "2026-11-17T14:30:00Z",
    },
    {
        "id": 2,
        "title": "Implement Custom React Hooks (useFetch & useDebounce)",
        "description": "Handle lifecycle, AbortController request cleanup, and debounced input filtering.",
        "status": "COMPLETED",
        "priority": "HIGH",
        "due_date": "2026-11-21",
        "user_id": 1,
        "created_at": "2026-11-17T10:15:00Z",
        "updated_at": "2026-11-17T16:00:00Z",
    },
    {
        "id": 3,
        "title": "Write Unit & Integration Tests using React Testing Library",
        "description": "Cover Button, LoginForm, and TodoList with 16 automated tests in Vitest.",
        "status": "COMPLETED",
        "priority": "MEDIUM",
        "due_date": "2026-11-24",
        "user_id": 1,
        "created_at": "2026-11-24T11:00:00Z",
        "updated_at": "2026-11-24T17:45:00Z",
    },
    {
        "id": 4,
        "title": "Build FastAPI Product APIs with Interactive Docs",
        "description": "Create GET, POST, query filters, and Pydantic schemas documented via Swagger UI.",
        "status": "IN_PROGRESS",
        "priority": "URGENT",
        "due_date": "2026-11-27",
        "user_id": 1,
        "created_at": "2026-11-25T08:30:00Z",
        "updated_at": "2026-11-25T08:30:00Z",
    },
    {
        "id": 5,
        "title": "Design PostgreSQL Task Tables with SQLAlchemy ORM",
        "description": "Define database models, primary/foreign keys, and Alembic database migrations.",
        "status": "TODO",
        "priority": "HIGH",
        "due_date": "2026-11-30",
        "user_id": 2,
        "created_at": "2026-11-25T09:00:00Z",
        "updated_at": "2026-11-25T09:00:00Z",
    },
    {
        "id": 6,
        "title": "Implement JWT Authentication & User Specific Authorization",
        "description": "Secure GraphQL queries and FastAPI routes so users only access their own tasks.",
        "status": "TODO",
        "priority": "URGENT",
        "due_date": "2026-12-04",
        "user_id": 1,
        "created_at": "2026-11-25T09:15:00Z",
        "updated_at": "2026-11-25T09:15:00Z",
    },
]


class TaskRepository:
    """In-memory data store for Task CRUD operations."""

    def __init__(self):
        self._tasks: List[Dict] = [t.copy() for t in INITIAL_TASKS]
        self._next_id = max(t["id"] for t in self._tasks) + 1

    def list_all(self) -> List[Dict]:
        return self._tasks

    def get_by_id(self, task_id: int) -> Optional[Dict]:
        for t in self._tasks:
            if t["id"] == task_id:
                return t
        return None

    def create(self, task_dict: Dict) -> Dict:
        now = datetime.now().isoformat() + "Z"
        task_dict["id"] = self._next_id
        task_dict["created_at"] = now
        task_dict["updated_at"] = now
        self._next_id += 1
        self._tasks.append(task_dict)
        return task_dict

    def update(self, task_id: int, updates: Dict) -> Optional[Dict]:
        task = self.get_by_id(task_id)
        if not task:
            return None

        for k, v in updates.items():
            if v is not None:
                task[k] = v

        task["updated_at"] = datetime.now().isoformat() + "Z"
        return task

    def delete(self, task_id: int) -> bool:
        task = self.get_by_id(task_id)
        if not task:
            return False
        self._tasks.remove(task)
        return True

    def get_summary(self) -> Dict:
        total = len(self._tasks)
        todo = sum(1 for t in self._tasks if t["status"] == "TODO")
        in_progress = sum(1 for t in self._tasks if t["status"] == "IN_PROGRESS")
        completed = sum(1 for t in self._tasks if t["status"] == "COMPLETED")
        urgent = sum(1 for t in self._tasks if t["priority"] == "URGENT")
        rate = round((completed / total) * 100, 2) if total > 0 else 0.0

        return {
            "total_tasks": total,
            "todo_count": todo,
            "in_progress_count": in_progress,
            "completed_count": completed,
            "urgent_count": urgent,
            "completion_rate_percentage": rate,
        }

    def reset_defaults(self):
        self._tasks = [t.copy() for t in INITIAL_TASKS]
        self._next_id = max(t["id"] for t in self._tasks) + 1


task_db = TaskRepository()
