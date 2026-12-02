# ============================================================================
# Day 24: Task Management Data Models & Schemas
# Topic: REST CRUD Schemas with Pydantic Validation
# ============================================================================

from typing import Optional
from enum import Enum
from pydantic import BaseModel, Field
from datetime import datetime


class TaskStatus(str, Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class TaskPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    URGENT = "URGENT"


class TaskBase(BaseModel):
    """Shared task attributes across create, update and response models."""
    title: str = Field(..., min_length=3, max_length=150, description="Task headline summary", example="Implement JWT Auth Middleware")
    description: Optional[str] = Field(None, max_length=1000, description="Detailed criteria or backlog description")
    status: TaskStatus = Field(default=TaskStatus.TODO, description="Workflow execution state")
    priority: TaskPriority = Field(default=TaskPriority.MEDIUM, description="Task urgency tier")
    due_date: Optional[str] = Field(None, description="Target completion date (YYYY-MM-DD)", example="2026-12-01")
    user_id: int = Field(default=1, ge=1, description="Assigned user ID")


class TaskCreate(TaskBase):
    """Request schema for task creation."""
    pass


class TaskUpdate(BaseModel):
    """Request schema for complete or partial task modification."""
    title: Optional[str] = Field(None, min_length=3, max_length=150)
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    due_date: Optional[str] = None
    user_id: Optional[int] = Field(None, ge=1)


class TaskStatusUpdate(BaseModel):
    """Specialized schema for fast status transitions (e.g. Kanban drops)."""
    status: TaskStatus = Field(..., description="Updated task status")


class TaskResponse(TaskBase):
    """Complete task schema returned in responses including server timestamps."""
    id: int = Field(..., description="Unique integer primary key identifier")
    created_at: str = Field(..., description="Creation ISO timestamp")
    updated_at: str = Field(..., description="Last modification ISO timestamp")

    class Config:
        from_attributes = True


class TaskAnalyticsSummary(BaseModel):
    """Statistical summary of current task distribution."""
    total_tasks: int
    todo_count: int
    in_progress_count: int
    completed_count: int
    urgent_count: int
    completion_rate_percentage: float
