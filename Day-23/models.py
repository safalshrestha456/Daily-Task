# ============================================================================
# Day 23: Pydantic Data Models & Validation Schemas
# Topic: FastAPI Request & Response Modeling with Pydantic
# ============================================================================

from typing import List, Optional
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime


class ProductBase(BaseModel):
    """Base schema holding shared product fields."""
    title: str = Field(..., min_length=3, max_length=120, description="Product display title", example="Mechanical Keyboard Pro")
    description: str = Field(..., min_length=5, max_length=1000, description="Detailed product description")
    price: float = Field(..., gt=0, description="Product retail price in USD (must be > 0)", example=149.99)
    category: str = Field(..., min_length=2, max_length=50, description="Product category", example="Hardware")
    in_stock: bool = Field(default=True, description="Inventory availability flag")
    stock_quantity: int = Field(default=10, ge=0, description="Available unit count in warehouse")
    tags: List[str] = Field(default_factory=list, description="Categorization tags")


class ProductCreate(ProductBase):
    """Request schema for creating a new product."""
    pass


class ProductUpdate(BaseModel):
    """Request schema for updating product fields partially."""
    title: Optional[str] = Field(None, min_length=3, max_length=120)
    description: Optional[str] = Field(None, min_length=5, max_length=1000)
    price: Optional[float] = Field(None, gt=0)
    category: Optional[str] = None
    in_stock: Optional[bool] = None
    stock_quantity: Optional[int] = Field(None, ge=0)
    tags: Optional[List[str]] = None


class ProductResponse(ProductBase):
    """Response schema returned to clients including server-generated metadata."""
    id: int = Field(..., description="Unique product integer ID", example=1)
    sku: str = Field(..., description="Stock Keeping Unit identifier", example="PRD-101")
    created_at: str = Field(..., description="Creation ISO timestamp")

    class Config:
        from_attributes = True


class CategorySummary(BaseModel):
    """Aggregate statistics for a product category."""
    category: str
    product_count: int
    average_price: float
    total_stock: int
