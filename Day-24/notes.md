# Day 24 Study Notes: REST CRUD Architecture & HTTP Method Standards

## 1. REST (Representational State Transfer) Principles

REST is an architectural style for distributed hypermedia systems based on 6 core constraints:
1. **Client-Server Architecture:** Separation of user interface concerns (React) from data storage and business logic concerns (FastAPI).
2. **Statelessness:** Each request from client to server must contain all necessary information; server stores no client session context on disk.
3. **Cacheability:** Responses must implicitly or explicitly define themselves as cacheable or non-cacheable.
4. **Uniform Interface:** Resources are identified by URIs (`/api/v1/tasks`), manipulated through representations (JSON), and self-descriptive.
5. **Layered System:** The client cannot ordinarily tell whether it is connected directly to the end server or an intermediate proxy / load balancer.

---

## 2. HTTP Methods Comparison & Idempotence

> **Idempotence:** An HTTP method is idempotent if making the same request multiple times produces the exact same side-effects on the server as making it once.

| Method | Target | Purpose | Idempotent? | Safe? | Success Status |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **`GET`** | `/tasks` or `/tasks/{id}` | Read resource representation | **Yes** | **Yes** | `200 OK` |
| **`POST`** | `/tasks` | Create new resource | **No** | **No** | `201 Created` |
| **`PUT`** | `/tasks/{id}` | Replace entire resource | **Yes** | **No** | `200 OK` |
| **`PATCH`** | `/tasks/{id}/status` | Partially modify resource | **No** | **No** | `200 OK` |
| **`DELETE`** | `/tasks/{id}` | Delete resource | **Yes** | **No** | `200 OK` / `204 No Content` |

---

## 3. Path Parameters vs Query Parameters

### Path Parameters
- Used to **uniquely identify** a single resource in the hierarchy:
  - Example: `GET /api/v1/tasks/42`
  - Example: `GET /api/v1/users/5/tasks`

### Query Parameters
- Used to **filter, sort, search, or paginate** a collection:
  - Example: `GET /api/v1/tasks?status=IN_PROGRESS&priority=URGENT`
  - Example: `GET /api/v1/tasks?limit=10&skip=20`
  - Example: `GET /api/v1/tasks?search=GraphQL`

---

## 4. `PUT` vs `PATCH` Nuances

- **`PUT` (Full Replacement):** The client sends the entire representation of the resource. If optional fields are omitted from the payload, they may be overwritten with null/defaults.
- **`PATCH` (Partial Mutation):** The client sends only the specific attributes that need changing (e.g. dragging a task to `COMPLETED` on a Kanban board).

---

## 5. Bridging REST to GraphQL (Preparing for Day 25)

While REST uses multiple endpoints (`GET /tasks`, `POST /tasks`, `GET /users`) with fixed response payloads, **GraphQL** exposes a single endpoint (`POST /graphql`) where clients request exactly the fields they need using **Queries** and **Mutations**.
