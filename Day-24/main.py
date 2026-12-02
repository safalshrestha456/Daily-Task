# ============================================================================
# Day 24: Task Management REST CRUD API
# Topic: REST Operations (GET, POST, PUT, PATCH, DELETE) & Query/Path Parameters
# ============================================================================

import sys
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query, status
from models import (
    TaskCreate,
    TaskUpdate,
    TaskStatusUpdate,
    TaskResponse,
    TaskAnalyticsSummary,
    TaskStatus,
    TaskPriority,
)
from database import task_db

# Initialize FastAPI application
app = FastAPI(
    title="TaskFlow Core REST API",
    description="Enterprise Task Management REST CRUD service powering Kanban boards, sprint telemetry, and workload tracking.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


# ============================================================================
# Root Health & Discovery Endpoint
# ============================================================================

@app.get("/", tags=["System"], summary="API Root & Discovery")
def api_root():
    return {
        "service": "TaskFlow Core REST API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "list_tasks": "GET /api/v1/tasks",
            "get_task": "GET /api/v1/tasks/{task_id}",
            "create_task": "POST /api/v1/tasks",
            "update_task": "PUT /api/v1/tasks/{task_id}",
            "patch_status": "PATCH /api/v1/tasks/{task_id}/status",
            "delete_task": "DELETE /api/v1/tasks/{task_id}",
            "analytics": "GET /api/v1/tasks/stats/summary",
        }
    }


# ============================================================================
# 1. READ: List Tasks with Filtering, Searching & Pagination (GET)
# ============================================================================

@app.get(
    "/api/v1/tasks",
    response_model=List[TaskResponse],
    tags=["Tasks"],
    summary="List all tasks with optional filters",
)
def list_tasks(
    status_filter: Optional[TaskStatus] = Query(default=None, alias="status", description="Filter by task status"),
    priority_filter: Optional[TaskPriority] = Query(default=None, alias="priority", description="Filter by urgency tier"),
    user_id: Optional[int] = Query(default=None, description="Filter by assigned user ID"),
    search: Optional[str] = Query(default=None, description="Keyword search in title or description"),
    limit: int = Query(default=20, ge=1, le=100, description="Page size limit"),
    skip: int = Query(default=0, ge=0, description="Offset items to skip"),
):
    tasks = task_db.list_all()

    # Filter by status
    if status_filter and isinstance(status_filter, TaskStatus):
        tasks = [t for t in tasks if t["status"] == status_filter.value]

    # Filter by priority
    if priority_filter and isinstance(priority_filter, TaskPriority):
        tasks = [t for t in tasks if t["priority"] == priority_filter.value]

    # Filter by user_id
    if user_id is not None and isinstance(user_id, int):
        tasks = [t for t in tasks if t.get("user_id") == user_id]

    # Keyword search
    if search and isinstance(search, str):
        q = search.lower().strip()
        tasks = [
            t for t in tasks
            if q in t["title"].lower() or q in (t.get("description") or "").lower()
        ]

    limit_val = limit if isinstance(limit, int) else 20
    skip_val = skip if isinstance(skip, int) else 0

    return tasks[skip_val : skip_val + limit_val]


# ============================================================================
# 2. READ: Get Task by Path Parameter (GET)
# ============================================================================

@app.get(
    "/api/v1/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["Tasks"],
    summary="Get detailed task by ID",
)
def get_task(task_id: int):
    task = task_db.get_by_id(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with ID #{task_id} not found."
        )
    return task


# ============================================================================
# 3. CREATE: Add New Task (POST)
# ============================================================================

@app.post(
    "/api/v1/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"],
    summary="Create a new task in backlog",
)
def create_task(payload: TaskCreate):
    task_dict = payload.model_dump()
    # Serialize enum values to raw strings for persistence
    task_dict["status"] = task_dict["status"].value if hasattr(task_dict["status"], "value") else task_dict["status"]
    task_dict["priority"] = task_dict["priority"].value if hasattr(task_dict["priority"], "value") else task_dict["priority"]
    created_task = task_db.create(task_dict)
    return created_task


# ============================================================================
# 4. UPDATE: Full Task Modification (PUT)
# ============================================================================

@app.put(
    "/api/v1/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["Tasks"],
    summary="Update an existing task",
)
def update_task(task_id: int, payload: TaskUpdate):
    updates = payload.model_dump(exclude_unset=True)
    if "status" in updates and hasattr(updates["status"], "value"):
        updates["status"] = updates["status"].value
    if "priority" in updates and hasattr(updates["priority"], "value"):
        updates["priority"] = updates["priority"].value

    updated_task = task_db.update(task_id, updates)
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task #{task_id} not found for update."
        )
    return updated_task


# ============================================================================
# 5. PARTIAL UPDATE: Quick Status Transition (PATCH)
# ============================================================================

@app.patch(
    "/api/v1/tasks/{task_id}/status",
    response_model=TaskResponse,
    tags=["Tasks"],
    summary="Quick status transition for Kanban workflows",
)
def patch_task_status(task_id: int, payload: TaskStatusUpdate):
    new_status = payload.status.value if hasattr(payload.status, "value") else payload.status
    updated_task = task_db.update(task_id, {"status": new_status})
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task #{task_id} not found."
        )
    return updated_task


# ============================================================================
# 6. DELETE: Remove Task (DELETE)
# ============================================================================

@app.delete(
    "/api/v1/tasks/{task_id}",
    tags=["Tasks"],
    summary="Delete a task by ID",
)
def delete_task(task_id: int):
    success = task_db.delete(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Cannot delete task #{task_id}: task does not exist."
        )
    return {
        "success": True,
        "message": f"Task #{task_id} successfully deleted from the database.",
        "deleted_id": task_id
    }


# ============================================================================
# 7. ANALYTICS: Sprint Status & Velocity Summary (GET)
# ============================================================================

@app.get(
    "/api/v1/tasks/stats/summary",
    response_model=TaskAnalyticsSummary,
    tags=["Analytics"],
    summary="Get aggregated sprint statistics",
)
def get_task_statistics():
    return task_db.get_summary()


# ============================================================================
# Automated Self-Tests
# ============================================================================

def run_self_tests():
    """Verify all CRUD endpoints directly via assertion tests."""
    print("\n[TEST] Executing Day 24 Task Management REST CRUD Verification Suite...")

    # 1. Health check
    root = api_root()
    assert root["service"] == "TaskFlow Core REST API"
    print("  ✓ api_root() discovery verified.")

    # 2. List all tasks
    all_tasks = list_tasks()
    assert len(all_tasks) >= 6
    print(f"  ✓ list_tasks() returned {len(all_tasks)} items.")

    # 3. Filter by status
    completed_tasks = list_tasks(status_filter=TaskStatus.COMPLETED)
    assert len(completed_tasks) >= 3
    for t in completed_tasks:
        assert t["status"] == "COMPLETED"
    print("  ✓ list_tasks(status=COMPLETED) query filter verified.")

    # 4. Get by ID
    task_one = get_task(1)
    assert task_one["id"] == 1
    assert "React Router" in task_one["title"]
    print("  ✓ get_task(1) path parameter retrieval verified.")

    # 5. Create new task (POST)
    new_task_payload = TaskCreate(
        title="Setup PostgreSQL Container in Docker Compose",
        description="Write docker-compose.yml with healthchecks and persistent volume mounts.",
        status=TaskStatus.TODO,
        priority=TaskPriority.HIGH,
        due_date="2026-12-05",
        user_id=1
    )
    created = create_task(new_task_payload)
    new_id = created["id"]
    assert new_id > 6
    assert created["title"] == new_task_payload.title
    print(f"  ✓ create_task() generated new task #{new_id} (201 Created).")

    # 6. Full update (PUT)
    update_payload = TaskUpdate(
        title="Setup PostgreSQL & Redis in Docker Compose",
        priority=TaskPriority.URGENT
    )
    updated = update_task(new_id, update_payload)
    assert updated["title"] == "Setup PostgreSQL & Redis in Docker Compose"
    assert updated["priority"] == "URGENT"
    print(f"  ✓ update_task({new_id}) verified.")

    # 7. Quick status patch (PATCH)
    patch_payload = TaskStatusUpdate(status=TaskStatus.IN_PROGRESS)
    patched = patch_task_status(new_id, patch_payload)
    assert patched["status"] == "IN_PROGRESS"
    print(f"  ✓ patch_task_status({new_id}, IN_PROGRESS) verified.")

    # 8. Delete task (DELETE)
    del_res = delete_task(new_id)
    assert del_res["success"] is True
    assert del_res["deleted_id"] == new_id

    # Verify task is actually gone
    try:
        get_task(new_id)
        assert False, "Deleted task should raise 404"
    except HTTPException as e:
        assert e.status_code == 404
        print(f"  ✓ delete_task({new_id}) confirmed removal.")

    # 9. Analytics summary
    stats = get_task_statistics()
    assert stats["total_tasks"] >= 6
    assert stats["completion_rate_percentage"] > 0
    print(f"  ✓ get_task_statistics() returned {stats['completion_rate_percentage']}% completion velocity.")

    print("[SUCCESS] All Day 24 REST CRUD endpoint assertions passed cleanly!\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_self_tests()
    else:
        run_self_tests()
        print("To start the live Uvicorn development server:")
        print("  uvicorn main:app --reload --port 8000")
