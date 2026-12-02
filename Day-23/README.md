# Day 23: FastAPI Introduction, Uvicorn, Interactive OpenAPI Docs & Product REST APIs

## 🎯 Day 23 Overview & Objectives

In **Day 23**, we build our first high-performance asynchronous REST backend in **Week 5: Python + FastAPI + GraphQL Backend Basics**:

1. **Why FastAPI?**
   - High performance comparable to NodeJS and Go (powered by Starlette and Pydantic).
   - Automatic interactive API documentation generation (Swagger UI at `/docs` and ReDoc at `/redoc`).
   - Standard Python type hints for robust data validation, serialization, and IDE auto-completion.
2. **Uvicorn ASGI Server:**
   - Asynchronous Server Gateway Interface (ASGI) handling high concurrency via non-blocking event loops.
3. **Pydantic Schemas & Data Validation (`models.py`):**
   - Field constraints (`min_length`, `gt=0`, `ge=0`, `max_length`).
   - Distinct request vs response models (`ProductCreate` vs `ProductResponse`).
4. **Product REST API Endpoints (`main.py`):**
   - `GET /`: API health check and documentation index.
   - `GET /api/v1/products`: Product listing with multi-parameter query filtering (`category`, `min_price`, `max_price`, `in_stock`, `search`, `limit`, `skip`).
   - `GET /api/v1/products/{product_id}`: Single product path parameter lookup with `HTTPException(status_code=404)`.
   - `POST /api/v1/products`: Product creation with body validation returning `201 Created`.
   - `GET /api/v1/categories/summary`: Category-level aggregation statistics.
5. **Self-Testing Verification Suite:**
   - Built-in automated assertion tests verifying status codes, filtering, validation, and error handling.

---

## 🏗️ Project Architecture & Components

```
Day-23/
├── models.py                          # Pydantic schemas (ProductBase, ProductCreate, ProductResponse)
├── database.py                        # In-memory repository with seed products data
├── main.py                            # FastAPI app, endpoints & automated self-tests
├── README.md                          # Comprehensive project documentation
└── notes.md                           # FastAPI, Uvicorn & REST fundamentals study guide
```

---

## 🚀 How to Run Locally

### Start Uvicorn Live Server
```bash
cd Day-23
uvicorn main:app --reload --port 8000
```

Once running, explore:
- **Interactive Swagger UI:** Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **Alternative ReDoc UI:** Visit [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
- **API Root / Health Check:** Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

### Run Automated Tests
```bash
python main.py --test
```

---

## 📌 Deliverables Checklist
- [x] Pydantic models for product creation and response ([models.py](./models.py))
- [x] In-memory catalog database repository ([database.py](./database.py))
- [x] Full suite of Product REST endpoints (`GET`, `POST`, Path & Query parameters) ([main.py](./main.py))
- [x] Auto-generated OpenAPI / Swagger UI documentation at `/docs`
- [x] Built-in automated assertion verification test suite
- [x] Comprehensive conceptual study guide on FastAPI and ASGI ([notes.md](./notes.md))
