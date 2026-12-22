from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import datetime
from .models import Product, Order, ProductUpdate

class ProductRepository(ABC):
    @abstractmethod
    async def get_all_products(self) -> List[Product]:
        """Retrieve all products from the database"""
        pass

    @abstractmethod
    async def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Retrieve a product by its ID"""
        pass

    @abstractmethod
    async def create_product(self, product: Product) -> Product:
        """Create a new product in the database"""
        pass

    @abstractmethod
    async def update_product(self, product_id: str, update_data: ProductUpdate) -> Optional[Product]:
        """Update an existing product"""
        pass

    @abstractmethod
    async def delete_product(self, product_id: str) -> bool:
        """Delete a product from the database"""
        pass

class OrderRepository(ABC):
    @abstractmethod
    async def get_orders_by_user(self, user_id: str) -> List[Order]:
        """Retrieve all orders for a specific user"""
        pass

    @abstractmethod
    async def get_orders_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Order]:
        """Retrieve orders within a specific date range"""
        pass

    @abstractmethod
    async def create_order(self, order: Order) -> Order:
        """Create a new order in the database"""
        pass

    @abstractmethod
    async def get_order_by_id(self, order_id: str) -> Optional[Order]:
        """Retrieve an order by its ID"""
        pass

class DatabaseClient(ABC):
    @abstractmethod
    async def connect(self):
        """Establish connection to the database"""
        pass

    @abstractmethod
    async def disconnect(self):
        """Close the database connection"""
        pass

    @abstractmethod
    async def ensure_indexes(self):
        """Ensure required indexes exist in the database"""
        pass