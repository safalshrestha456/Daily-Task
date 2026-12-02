# ============================================================================
# Day 23: FastAPI Product Catalog API
# Topic: FastAPI, Uvicorn, Interactive OpenAPI Docs, Routing, GET & POST
# ============================================================================

import sys
from datetime import datetime
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query, status
from fastapi.responses import JSONResponse
from models import ProductCreate, ProductResponse, CategorySummary
from database import db

# Initialize FastAPI application with rich OpenAPI metadata
app = FastAPI(
    title="DevGear Product Catalog API",
    description="A high-performance asynchronous REST API built with FastAPI, Pydantic, and Uvicorn.",
    version="1.0.0",
    docs_url="/docs",      # Swagger UI endpoint
    redoc_url="/redoc",    # ReDoc alternative documentation endpoint
)


# ============================================================================
# Endpoint 1: Root / Health Check
# ============================================================================

@app.get(
    "/",
    tags=["Root"],
    summary="API Health Check & Documentation Index",
    response_description="Server health status and documentation hyperlinks",
)
def api_root():
    return {
        "service": "DevGear Product Catalog API",
        "status": "healthy",
        "timestamp": datetime.now().isoformat() + "Z",
        "documentation": {
            "swagger_ui": "/docs",
            "redoc": "/redoc",
            "openapi_json": "/openapi.json"
        },
        "endpoints": {
            "list_products": "GET /api/v1/products",
            "get_product": "GET /api/v1/products/{product_id}",
            "create_product": "POST /api/v1/products",
            "category_summary": "GET /api/v1/categories/summary",
        }
    }


# ============================================================================
# Endpoint 2: GET /api/v1/products (List with Query Filtering)
# ============================================================================

@app.get(
    "/api/v1/products",
    response_model=List[ProductResponse],
    tags=["Products"],
    summary="List Products with Filtering & Pagination",
)
def list_products(
    category: Optional[str] = Query(default=None, description="Filter by exact category name"),
    min_price: Optional[float] = Query(default=None, ge=0, description="Minimum price filter"),
    max_price: Optional[float] = Query(default=None, ge=0, description="Maximum price filter"),
    in_stock: Optional[bool] = Query(default=None, description="Filter by inventory availability"),
    search: Optional[str] = Query(default=None, description="Search keyword in title or description"),
    limit: int = Query(default=20, ge=1, le=100, description="Pagination page limit"),
    skip: int = Query(default=0, ge=0, description="Pagination items to skip"),
):
    results = db.list_all()

    # Filter by category if provided as string
    if category and isinstance(category, str):
        results = [p for p in results if p["category"].lower() == category.lower().strip()]

    # Filter by minimum price
    if min_price is not None and isinstance(min_price, (int, float)):
        results = [p for p in results if p["price"] >= min_price]

    # Filter by maximum price
    if max_price is not None and isinstance(max_price, (int, float)):
        results = [p for p in results if p["price"] <= max_price]

    # Filter by in_stock
    if in_stock is not None and isinstance(in_stock, bool):
        results = [p for p in results if p["in_stock"] == in_stock]

    # Search keyword
    if search and isinstance(search, str):
        q = search.lower().strip()
        results = [
            p for p in results
            if q in p["title"].lower() or q in p["description"].lower() or q in p["sku"].lower()
        ]

    limit_val = limit if isinstance(limit, int) else 20
    skip_val = skip if isinstance(skip, int) else 0

    # Apply pagination slice
    return results[skip_val : skip_val + limit_val]


# ============================================================================
# Endpoint 3: GET /api/v1/products/{product_id} (Path Parameter Lookup)
# ============================================================================

@app.get(
    "/api/v1/products/{product_id}",
    response_model=ProductResponse,
    tags=["Products"],
    summary="Get Single Product by ID",
)
def get_product_by_id(product_id: int):
    product = db.get_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID '{product_id}' was not found in the catalog.",
        )
    return product


# ============================================================================
# Endpoint 4: POST /api/v1/products (Create with Body Validation)
# ============================================================================

@app.post(
    "/api/v1/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Products"],
    summary="Create a New Product",
)
def create_product(payload: ProductCreate):
    product_dict = payload.model_dump()
    product_dict["created_at"] = datetime.now().isoformat() + "Z"
    new_product = db.create(product_dict)
    return new_product


# ============================================================================
# Endpoint 5: GET /api/v1/categories/summary (Aggregation)
# ============================================================================

@app.get(
    "/api/v1/categories/summary",
    response_model=List[CategorySummary],
    tags=["Analytics"],
    summary="Get Category Level Aggregated Statistics",
)
def get_categories_summary():
    products = db.list_all()
    categories = {}

    for p in products:
        c = p["category"]
        if c not in categories:
            categories[c] = {"items": [], "total_stock": 0}
        categories[c]["items"].append(p["price"])
        categories[c]["total_stock"] += p.get("stock_quantity", 0)

    summary_list = []
    for cat_name, data in categories.items():
        count = len(data["items"])
        avg_price = sum(data["items"]) / count if count > 0 else 0.0
        summary_list.append({
            "category": cat_name,
            "product_count": count,
            "average_price": round(avg_price, 2),
            "total_stock": data["total_stock"]
        })

    return sorted(summary_list, key=lambda x: x["product_count"], reverse=True)


# ============================================================================
# Automated Self-Tests via FastAPI TestClient
# ============================================================================

def run_self_tests():
    """Execute direct endpoint logic verification tests."""
    print("\n[TEST] Running FastAPI Product API Verification Suite...")

    # 1. Health check test
    res = api_root()
    assert res["status"] == "healthy"
    print("  ✓ api_root() health check verified.")

    # 2. List products test
    items = list_products()
    assert len(items) >= 5
    print(f"  ✓ list_products() returned {len(items)} items.")

    # 3. Query filter test (category)
    hardware_items = list_products(category="Hardware")
    assert len(hardware_items) >= 2
    for item in hardware_items:
        assert item["category"] == "Hardware"
    print("  ✓ list_products(category='Hardware') query filtering verified.")

    # 4. Path parameter lookup
    product = get_product_by_id(1)
    assert product["id"] == 1
    assert "Mechanical Keyboard" in product["title"]
    print("  ✓ get_product_by_id(1) lookup verified.")

    # 5. Not found 404 test
    try:
        get_product_by_id(99999)
        assert False, "Should have raised 404 HTTPException"
    except HTTPException as e:
        assert e.status_code == 404
        print("  ✓ get_product_by_id(99999) properly raised 404 HTTPException.")

    # 6. POST create product test
    new_payload = ProductCreate(
        title="USB-C Braided Cable 2M",
        description="High durability 100W PD charging and data cable.",
        price=19.99,
        category="Accessories",
        in_stock=True,
        stock_quantity=100,
        tags=["cables", "usb-c"]
    )
    created = create_product(new_payload)
    assert created["title"] == "USB-C Braided Cable 2M"
    assert created["id"] > 0
    print(f"  ✓ create_product() created product ID #{created['id']} with SKU {created['sku']}.")

    # 7. Category summary aggregation test
    summary = get_categories_summary()
    assert len(summary) >= 3
    print("  ✓ get_categories_summary() aggregation verified.")

    print("[SUCCESS] All Day 23 FastAPI endpoint assertions passed cleanly!\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_self_tests()
    else:
        # Run automated test verification by default or start uvicorn
        run_self_tests()
        print("To start the live Uvicorn development server:")
        print("  uvicorn main:app --reload --port 8000")
