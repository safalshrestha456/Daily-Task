# Day 25: GraphQL Backend Introduction (Schema, Types, Queries, Mutations & Resolvers)

## 🎯 Day 25 Overview & Objectives

In **Day 25**, we conclude **Week 5: Python + FastAPI + GraphQL Backend Basics** by transitioning from multi-endpoint REST APIs (Day 24) to a strongly-typed **GraphQL API** built with **FastAPI** and **Strawberry GraphQL**:

1. **GraphQL Schema Definition Language (SDL) in Python:**
   - **Enums (`@strawberry.enum`):** `TaskStatusEnum`, `TaskPriorityEnum`.
   - **Object Types (`@strawberry.type`):** `TaskType`, `TaskStatsType`, `DeleteResultType`.
   - **Input Types (`@strawberry.input`):** `CreateTaskInput`, `UpdateTaskInput`.
2. **Queries & Resolvers (`Query`):**
   - `getTasks(status, priority, search)`: Fetch tasks with optional server-side filtering and request only needed fields.
   - `getTaskById(taskId)`: Retrieve a single task or `null` if not found.
   - `getTaskStats`: Compute sprint completion metrics (`totalTasks`, `completedCount`, `completionRate`).
3. **Mutations & Resolvers (`Mutation`):**
   - `createTask(input)`: Create a new task with domain validation.
   - `updateTask(taskId, input)`: Partially modify title, description, status, priority, or due date.
   - `deleteTask(taskId)`: Remove a task and return a typed `DeleteResultType` payload.
4. **Interactive GraphiQL Playground:**
   - Mounted directly at `POST/GET /graphql` via `strawberry.fastapi.GraphQLRouter`.
5. **Automated GraphQL Verification Suite:**
   - Executes real GraphQL query/mutation operations using `schema.execute_sync()`.

---

## 🏗️ Project Architecture & Components

```
Day-25/
├── database.py                        # In-memory TaskRepository with seeded sprint tasks
├── schema.py                          # Strawberry GraphQL enums, types, inputs, Query & Mutation resolvers
├── main.py                            # FastAPI server with /graphql router & GraphQL test suite
├── README.md                          # Project documentation & sample GraphQL operations
└── notes.md                           # GraphQL concepts, REST vs GraphQL, & study notes
```

---

## 🚀 How to Run Locally

### 1. Start the GraphQL Server
```bash
cd Day-25
uvicorn main:app --reload --port 8000
```

Open your browser to the built-in **GraphiQL Playground**:
- **GraphiQL IDE:** [http://127.0.0.1:8000/graphql](http://127.0.0.1:8000/graphql)
- **Health Check:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

### 2. Sample Operations to Test in GraphiQL

#### Fetch Tasks (Query)
```graphql
query {
  getTasks(status: TODO) {
    id
    title
    priority
    dueDate
  }
}
```

#### Create Task (Mutation)
```graphql
mutation {
  createTask(input: {
    title: "Setup PostgreSQL Database",
    description: "Create users and tasks tables with SQLAlchemy.",
    priority: HIGH,
    dueDate: "2026-12-01"
  }) {
    id
    title
    status
    createdAt
  }
}
```

### 3. Run Automated Verification Tests
```bash
python main.py --test
```

---

## 📌 Deliverables Checklist
- [x] Strawberry GraphQL enums, object types, and input types ([schema.py](./schema.py))
- [x] Query resolvers (`getTasks`, `getTaskById`, `getTaskStats`)
- [x] Mutation resolvers (`createTask`, `updateTask`, `deleteTask`)
- [x] FastAPI integration with GraphiQL Playground at `/graphql` ([main.py](./main.py))
- [x] In-memory task storage with seed records ([database.py](./database.py))
- [x] Automated GraphQL execution test suite (`--test`)
- [x] Comprehensive GraphQL study notes ([notes.md](./notes.md))
