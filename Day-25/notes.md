# Day 25 Study Notes: GraphQL Backend Architecture (Schema, Types, Queries, Mutations & Resolvers)

## 1. What is GraphQL and Why Use It?

**GraphQL** is a query language for APIs and a server-side runtime for fulfilling those queries with your existing data.

### Solving REST's Core Limitations:
1. **Eliminates Over-fetching:** In REST, `GET /tasks/1` returns all 10 fields of a task even if a dashboard card only displays `id` and `title`. In GraphQL, the client asks for `{ id title }` and receives **only** those two fields.
2. **Eliminates Under-fetching:** Instead of making multiple round-trips (`GET /tasks`, `GET /tasks/stats`), a single GraphQL query can fetch both `getTasks` and `getTaskStats` in one HTTP `POST /graphql` call.
3. **Strongly Typed Contract:** Every field, argument, and return object has an explicit type, powering auto-complete in GraphiQL and Apollo Client code generation.

---

## 2. REST vs GraphQL Comparison

| Aspect | REST API (Day 24) | GraphQL API (Day 25) |
| :--- | :--- | :--- |
| **Endpoints** | Multiple URLs (`/tasks`, `/tasks/1`, `/tasks/stats`) | Single endpoint (`/graphql`) |
| **HTTP Verbs** | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` | Usually `POST` (Queries & Mutations) |
| **Data Shape** | Server decides response JSON shape | **Client** specifies exact fields needed |
| **Schema** | Optional (OpenAPI/Swagger) | Mandatory, strongly typed SDL |
| **Versioning** | `/api/v1/...`, `/api/v2/...` | Evolve schema without breaking existing queries |

---

## 3. Core Building Blocks in Strawberry GraphQL

### 1. Object Types (`@strawberry.type`)
Define what fields clients can query on a returned object:
```python
@strawberry.type
class TaskType:
    id: int
    title: str
    status: TaskStatusEnum
```

### 2. Input Types (`@strawberry.input`)
Dedicated shapes for arguments passed into **Mutations** (cleanly separates read shapes from write payloads):
```python
@strawberry.input
class CreateTaskInput:
    title: str
    priority: TaskPriorityEnum = TaskPriorityEnum.MEDIUM
```

### 3. Queries (`Query`) vs Mutations (`Mutation`)
- **Query:** Read-only operations that fetch data without side effects (analogous to `GET`).
- **Mutation:** Operations that create, update, or delete data on the server (analogous to `POST`, `PUT`, `DELETE`).

### 4. Resolvers
A **resolver** is the Python function bound to a GraphQL field that actually fetches or mutates data from the repository/database:
```python
@strawberry.field
def get_task_by_id(self, task_id: int) -> Optional[TaskType]:
    task = task_repo.get_by_id(task_id)
    return dict_to_task_type(task) if task else None
```

> **Note on Naming Conversion:** Strawberry automatically converts Python `snake_case` field/argument names (`get_tasks`, `task_id`, `due_date`) into GraphQL standard `camelCase` (`getTasks`, `taskId`, `dueDate`).

---

## 4. Preparing for Week 6 (PostgreSQL + SQLAlchemy + JWT)
Right now, `Day-25/database.py` stores tasks in memory (`self._tasks` list), meaning data resets when Uvicorn restarts. In **Week 6 (Days 26–30)**, we will:
1. Design relational `users` and `tasks` tables in **PostgreSQL** (Day 26).
2. Connect FastAPI and GraphQL resolvers to PostgreSQL using **SQLAlchemy ORM** (Days 27–28).
3. Protect `getTasks`, `createTask`, `updateTask`, and `deleteTask` with **JWT Authentication** so each user can only manage their own tasks (Days 29–30).
