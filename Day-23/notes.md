# Day 23 Study Notes: FastAPI, Uvicorn, Pydantic & REST API Architecture

## 1. WSGI vs ASGI: The Asynchronous Evolution

### Traditional WSGI (Web Server Gateway Interface)
- Used by Flask and traditional Django.
- Synchronous and synchronous-blocking: each incoming request occupies an entire thread or worker process until completion.
- Struggles with high concurrent I/O, WebSockets, and long-lived streaming connections.

### Modern ASGI (Asynchronous Server Gateway Interface)
- Implemented by **Uvicorn** and consumed by **FastAPI** / Starlette.
- Supports asynchronous Python (`async` / `await`) on an event loop.
- A single process worker can handle thousands of concurrent requests by yielding execution while waiting on I/O (database, external APIs, disk reads).

---

## 2. FastAPI Request Data Sources

FastAPI automatically parses and validates data depending on how parameters are declared in route signatures:

| Parameter Location | Declaration Example | Where Data Comes From |
| :--- | :--- | :--- |
| **Path Parameter** | `def get_item(item_id: int):` | Extracted from URL path (`/items/42`) |
| **Query Parameter** | `def list_items(limit: int = 10):` | Extracted from URL query string (`/items?limit=10`) |
| **Request Body** | `def create(payload: ProductCreate):` | Parsed and validated from JSON payload body |
| **Header** | `def auth(token: str = Header(...)):` | Extracted from HTTP request headers |

---

## 3. Pydantic v2 Validation Engine

FastAPI relies on Pydantic to enforce data integrity:
- If a client sends `"price": -15`, Pydantic intercepts the payload **before** the route code runs and returns a structured `422 Unprocessable Entity` response.
- `model.model_dump()` converts validated Pydantic instances into standard Python dictionaries.

```python
from pydantic import BaseModel, Field

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    priority: str = Field(default="MEDIUM", pattern="^(LOW|MEDIUM|HIGH|URGENT)$")
    due_date: str
```

---

## 4. HTTP Status Codes Standards in REST

| Code | Constant | When to Return |
| :--- | :--- | :--- |
| **`200`** | `status.HTTP_200_OK` | Standard successful `GET`, `PUT`, `DELETE` operations |
| **`201`** | `status.HTTP_201_CREATED` | Successful resource creation via `POST` |
| **`400`** | `status.HTTP_400_BAD_REQUEST` | Client syntax error or illegal business operation |
| **`404`** | `status.HTTP_404_NOT_FOUND` | Resource identifier does not exist |
| **`422`** | `status.HTTP_422_UNPROCESSABLE_ENTITY` | Pydantic schema validation failure |
| **`500`** | `status.HTTP_500_INTERNAL_SERVER_ERROR` | Unhandled server exception |

---

## 5. Automatic OpenAPI & Swagger Documentation

FastAPI dynamically introspects your type hints, docstrings, and Pydantic models to generate interactive OpenAPI 3.0 documentation:
- **Swagger UI (`/docs`):** Allows frontend developers, QA engineers, and clients to execute test requests directly in the browser.
- **ReDoc (`/redoc`):** Clean, three-panel responsive API reference documentation.
