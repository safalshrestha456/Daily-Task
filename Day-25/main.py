# ============================================================================
# Day 25: FastAPI + Strawberry GraphQL Task API Server
# Topic: Mounting GraphQLRouter, GraphiQL Playground & Executing Schema Tests
# ============================================================================

import sys
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from schema import schema

# Initialize FastAPI application
app = FastAPI(
    title="TaskFlow GraphQL API",
    description="GraphQL backend service built with FastAPI and Strawberry GraphQL for Task queries and mutations.",
    version="1.0.0",
)

# Create GraphQL ASGI router with interactive GraphiQL UI enabled at /graphql
graphql_app = GraphQLRouter(schema)

# Mount the single GraphQL endpoint
app.include_router(graphql_app, prefix="/graphql")


# ============================================================================
# Root Endpoint: Service Overview & Sample Operations
# ============================================================================

@app.get("/", tags=["System"], summary="GraphQL Service Health & Playground Info")
def api_root():
    """Return service metadata and quick links for GraphiQL Playground."""
    return {
        "service": "TaskFlow GraphQL API",
        "status": "healthy",
        "graphql_endpoint": "/graphql",
        "playground": "Open http://127.0.0.1:8000/graphql in your browser for GraphiQL",
        "operations": {
            "queries": ["getTasks", "getTaskById", "getTaskStats"],
            "mutations": ["createTask", "updateTask", "deleteTask"],
        },
    }


# ============================================================================
# Automated Self-Tests via Strawberry schema.execute_sync()
# ============================================================================

def run_self_tests():
    """
    Execute real GraphQL query and mutation strings against the compiled schema
    to verify types, resolvers, filtering, mutations, and error handling.
    """
    print("\n[TEST] Running Day 25 GraphQL Schema & Resolver Verification Suite...")

    # 1. Test Query: getTasks (all seeded tasks)
    query_all = """
        query {
            getTasks {
                id
                title
                status
                priority
            }
        }
    """
    res = schema.execute_sync(query_all)
    assert res.errors is None, f"Unexpected GraphQL errors: {res.errors}"
    tasks = res.data["getTasks"]
    assert len(tasks) >= 4
    print(f"  ✓ Query getTasks returned {len(tasks)} tasks without errors.")

    # 2. Test Query with filter argument: getTasks(status: COMPLETED)
    query_filtered = """
        query {
            getTasks(status: COMPLETED) {
                id
                title
                status
            }
        }
    """
    res = schema.execute_sync(query_filtered)
    assert res.errors is None
    for t in res.data["getTasks"]:
        assert t["status"] == "COMPLETED"
    print("  ✓ Query getTasks(status: COMPLETED) filter argument verified.")

    # 3. Test Query: getTaskById
    query_by_id = """
        query GetSingleTask($id: Int!) {
            getTaskById(taskId: $id) {
                id
                title
                priority
            }
        }
    """
    res = schema.execute_sync(query_by_id, variable_values={"id": 1})
    assert res.errors is None
    assert res.data["getTaskById"]["id"] == 1
    print("  ✓ Query getTaskById(taskId: 1) verified with GraphQL variables.")

    # 4. Test Mutation: createTask
    mutation_create = """
        mutation CreateNewTask($input: CreateTaskInput!) {
            createTask(input: $input) {
                id
                title
                status
                priority
                dueDate
            }
        }
    """
    res = schema.execute_sync(
        mutation_create,
        variable_values={
            "input": {
                "title": "Integrate Apollo Client in React",
                "description": "Configure ApolloProvider and useQuery hook.",
                "status": "TODO",
                "priority": "HIGH",
                "dueDate": "2026-12-10",
                "userId": 1,
            }
        },
    )
    assert res.errors is None, f"Create mutation failed: {res.errors}"
    created = res.data["createTask"]
    created_id = created["id"]
    assert created["title"] == "Integrate Apollo Client in React"
    assert created["priority"] == "HIGH"
    print(f"  ✓ Mutation createTask created Task #{created_id}.")

    # 5. Test Mutation: updateTask
    mutation_update = """
        mutation UpdateTask($id: Int!, $input: UpdateTaskInput!) {
            updateTask(taskId: $id, input: $input) {
                id
                title
                status
            }
        }
    """
    res = schema.execute_sync(
        mutation_update,
        variable_values={
            "id": created_id,
            "input": {
                "status": "IN_PROGRESS",
            },
        },
    )
    assert res.errors is None
    assert res.data["updateTask"]["status"] == "IN_PROGRESS"
    print(f"  ✓ Mutation updateTask transitioned Task #{created_id} to IN_PROGRESS.")

    # 6. Test Query: getTaskStats
    query_stats = """
        query {
            getTaskStats {
                totalTasks
                completedCount
                completionRate
            }
        }
    """
    res = schema.execute_sync(query_stats)
    assert res.errors is None
    assert res.data["getTaskStats"]["totalTasks"] >= 5
    print(f"  ✓ Query getTaskStats verified (totalTasks={res.data['getTaskStats']['totalTasks']}).")

    # 7. Test Mutation: deleteTask
    mutation_delete = """
        mutation DeleteTask($id: Int!) {
            deleteTask(taskId: $id) {
                success
                message
                deletedId
            }
        }
    """
    res = schema.execute_sync(mutation_delete, variable_values={"id": created_id})
    assert res.errors is None
    assert res.data["deleteTask"]["success"] is True
    assert res.data["deleteTask"]["deletedId"] == created_id
    print(f"  ✓ Mutation deleteTask confirmed removal of Task #{created_id}.")

    # 8. Test Root Health endpoint directly
    root_res = api_root()
    assert root_res["status"] == "healthy"
    print("  ✓ FastAPI root health endpoint verified.")

    print("[SUCCESS] All Day 25 GraphQL queries and mutations passed cleanly!\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_self_tests()
    else:
        run_self_tests()
        print("To start the live GraphQL server & GraphiQL Playground:")
        print("  uvicorn main:app --reload --port 8000")
        print("Then visit: http://127.0.0.1:8000/graphql")
