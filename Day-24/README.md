# Day 24: REST CRUD API (GET, POST, PUT, PATCH, DELETE) & In-Memory Task Management

## 🎯 Day 24 Overview & Objectives

In **Day 24**, we build the complete REST backend for the **Full Stack Task Management System** in **Week 5: Python + FastAPI + GraphQL Backend Basics**:

1. **Full REST CRUD Matrix:**
   - **Create (`POST /api/v1/tasks`):** Inserts a new task into the backlog with Pydantic validation and returns `201 Created`.
   - **Read (`GET /api/v1/tasks`):** Multi-parameter query filtering (`status`, `priority`, `user_id`, `search`, `limit`, `skip`).
   - **Read Single (`GET /api/v1/tasks/{task_id}`):** Path parameter lookup with defensive `404 Not Found` handling.
   - **Full Update (`PUT /api/v1/tasks/{task_id}`):** Complete field replacement and validation.
   - **Partial Update (`PATCH /api/v1/tasks/{task_id}/status`):** Lightweight status transition optimized for drag-and-drop Kanban operations.
   - **Delete (`DELETE /api/v1/tasks/{task_id}`):** Resource removal returning deletion confirmation.
   - **Analytics (`GET /api/v1/tasks/stats/summary`):** Real-time sprint completion rates, task breakdown, and velocity rates.
2. **Pydantic Schemas & Typing:**
   - `TaskStatus` and `TaskPriority` string enums preventing invalid workflow states.
   - Granular separation of `TaskCreate`, `TaskUpdate`, `TaskStatusUpdate`, and `TaskResponse`.
3. **Automated Assertion Suite:**
   - Built-in verification testing all 7 endpoints, status codes, query filters, and data mutations.

---

## 🏗️ Project Architecture & Components

```
Day-24/
├── models.py                          # Pydantic schemas (TaskStatus, TaskPriority, TaskCreate, TaskResponse)
├── database.py                        # In-memory TaskRepository with initial seed tasks
├── main.py                            # FastAPI app, full CRUD routes & automated self-tests
├── README.md                          # Comprehensive project documentation
└── notes.md                           # REST architectural constraints & HTTP verbs guide
```

---

## 🚀 How to Run Locally

### Start Uvicorn Live Server
```bash
cd Day-24
uvicorn main:app --reload --port 8000
```

Once running, explore:
- **Interactive Swagger UI:** Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Alternative ReDoc UI:** Visit [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Run Automated Tests
```bash
python main.py --test
```

---

## 📌 Deliverables Checklist
- [x] Pydantic models for Task CRUD with enums ([models.py](./models.py))
- [x] In-memory repository with seed task dataset ([database.py](./database.py))
- [x] Comprehensive REST endpoints: `GET`, `POST`, `PUT`, `PATCH`, `DELETE` ([main.py](./main.py))
- [x] Dynamic query filtering and pagination
- [x] Sprint statistics aggregation endpoint
- [x] Built-in automated test suite passing 100%
- [x] In-depth conceptual study guide on REST architecture ([notes.md](./notes.md))
