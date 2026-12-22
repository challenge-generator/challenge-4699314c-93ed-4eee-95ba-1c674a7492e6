from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime
from enum import Enum

class Category(str, Enum):
    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    HOME = "home"
    BOOKS = "books"
    OTHER = "other"

class Product(BaseModel):
    id: str = Field(..., description="Unique identifier for the product")
    name: str = Field(..., min_length=1, max_length=100, description="Name of the product")
    price: float = Field(..., gt=0, description="Price of the product in USD")
    stock: int = Field(..., ge=0, description="Available stock quantity")
    category: Category = Field(..., description="Product category")

    @validator('name')
    def name_must_contain_letters(cls, v):
        if not any(c.isalpha() for c in v):
            raise ValueError('Name must contain at least one letter')
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "id": "prod_123",
                "name": "Wireless Headphones",
                "price": 99.99,
                "stock": 50,
                "category": "electronics"
            }
        }

class Order(BaseModel):
    id: str = Field(..., description="Unique identifier for the order")
    user_id: str = Field(..., description="Unique identifier for the user")
    product_id: str = Field(..., description="Unique identifier for the product")
    quantity: int = Field(..., gt=0, description="Quantity of product ordered")
    order_date: datetime = Field(default_factory=datetime.now, description="Date and time of order")

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be positive')
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "id": "order_456",
                "user_id": "user_789",
                "product_id": "prod_123",
                "quantity": 2,
                "order_date": "2023-10-15T14:30:00"
            }
        }

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    category: Optional[Category] = None

    @validator('name')
    def name_validator(cls, v):
        if v is not None and not any(c.isalpha() for c in v):
            raise ValueError('Name must contain at least one letter')
        return v