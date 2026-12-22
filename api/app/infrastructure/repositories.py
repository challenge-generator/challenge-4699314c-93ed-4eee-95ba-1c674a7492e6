from typing import List, Optional
from datetime import datetime

from app.domain.models import Product, Order, ProductUpdate
from app.domain.ports import ProductRepository, OrderRepository
from app.infrastructure.mongodb_client import MongoDBClient


class MongoProductRepository(ProductRepository):
    """Repositorio de productos implementado con MongoDB."""

    def __init__(self, mongodb_client: MongoDBClient):
        self._client = mongodb_client
        self._collection = self._client.db()["products"]

    async def get_all_products(self) -> List[Product]:
        """Obtiene todos los productos de la colección."""
        cursor = self._collection.find()
        products = []
        async for document in cursor:
            document.pop("_id", None)
            products.append(Product(**document))
        return products

    async def get_product_by_id(self, product_id: str) -> Optional[Product]:
        """Obtiene un producto por su ID."""
        document = await self._collection.find_one({"id": product_id})
        if document is None:
            return None
        document.pop("_id", None)
        return Product(**document)

    async def create_product(self, product: Product) -> Product:
        """Crea un nuevo producto en la base de datos."""
        product_dict = {
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "category": product.category.value if hasattr(product.category, 'value') else product.category
        }
        await self._collection.insert_one(product_dict)
        return product

    async def update_product(self, product_id: str, update_data: ProductUpdate) -> Optional[Product]:
        """Actualiza un producto existente."""
        update_dict = {}
        if update_data.name is not None:
            update_dict["name"] = update_data.name
        if update_data.price is not None:
            update_dict["price"] = update_data.price
        if update_data.stock is not None:
            update_dict["stock"] = update_data.stock
        if update_data.category is not None:
            update_dict["category"] = update_data.category.value if hasattr(update_data.category, 'value') else update_data.category

        if not update_dict:
            return await self.get_product_by_id(product_id)

        result = await self._collection.find_one_and_update(
            {"id": product_id},
            {"$set": update_dict},
            return_document=True
        )
        if result is None:
            return None
        result.pop("_id", None)
        return Product(**result)

    async def delete_product(self, product_id: str) -> bool:
        """Elimina un producto por su ID."""
        result = await self._collection.delete_one({"id": product_id})
        return result.deleted_count > 0


class MongoOrderRepository(OrderRepository):
    """Repositorio de pedidos implementado con MongoDB."""

    def __init__(self, mongodb_client: MongoDBClient):
        self._client = mongodb_client
        self._collection = self._client.db()["orders"]

    async def get_orders_by_user(self, user_id: str) -> List[Order]:
        """Obtiene todos los pedidos de un usuario específico."""
        if not user_id or not user_id.strip():
            raise ValueError("El user_id no puede estar vacío")

        cursor = self._collection.find({"user_id": user_id})
        orders = []
        async for document in cursor:
            document.pop("_id", None)
            order_date = document.get("order_date")
            if isinstance(order_date, str):
                document["order_date"] = datetime.fromisoformat(order_date.replace('Z', '+00:00'))
            elif hasattr(order_date, 'isoformat'):
                document["order_date"] = order_date
            orders.append(Order(**document))
        return orders

    async def get_orders_by_date_range(
        self, start_date: datetime, end_date: datetime
    ) -> List[Order]:
        """Obtiene pedidos dentro de un rango de fechas."""
        if start_date is None or end_date is None:
            raise ValueError("Las fechas de inicio y fin son obligatorias")

        if start_date > end_date:
            raise ValueError("La fecha de inicio no puede ser posterior a la fecha de fin")

        query = {
            "order_date": {
                "$gte": start_date.isoformat(),
                "$lte": end_date.isoformat()
            }
        }
        cursor = self._collection.find(query)
        orders = []
        async for document in cursor:
            document.pop("_id", None)
            order_date = document.get("order_date")
            if isinstance(order_date, str):
                document["order_date"] = datetime.fromisoformat(order_date.replace('Z', '+00:00'))
            elif hasattr(order_date, 'isoformat'):
                document["order_date"] = order_date
            orders.append(Order(**document))
        return orders

    async def create_order(self, order: Order) -> Order:
        """Crea un nuevo pedido en la base de datos."""
        order_dict = {
            "id": order.id,
            "user_id": order.user_id,
            "product_id": order.product_id,
            "quantity": order.quantity,
            "order_date": order.order_date.isoformat() if isinstance(order.order_date, datetime) else order.order_date
        }
        await self._collection.insert_one(order_dict)
        return order

    async def get_order_by_id(self, order_id: str) -> Optional[Order]:
        """Obtiene un pedido por su ID."""
        document = await self._collection.find_one({"id": order_id})
        if document is None:
            return None
        document.pop("_id", None)
        order_date = document.get("order_date")
        if isinstance(order_date, str):
            document["order_date"] = datetime.fromisoformat(order_date.replace('Z', '+00:00'))
        elif hasattr(order_date, 'isoformat'):
            document["order_date"] = order_date
        return Order(**document)