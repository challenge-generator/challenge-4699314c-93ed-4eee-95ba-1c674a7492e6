# TODO(reto): archivo stubbeado; implementa los cuerpos.
from typing import List, Optional
from datetime import datetime

from app.domain.models import Order
from app.domain.ports import OrderRepository


class OrderNotFoundError(Exception):
    def __init__(self, user_id: str):
        self.user_id = user_id
        super().__init__(f"No se encontraron órdenes para el usuario: {user_id}")


class InvalidQueryFilterError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class OrderQueryService:
    def __init__(self, order_repository: OrderRepository):
        self._order_repository = order_repository

    async def find_by_user(self, user_id: str) -> List[Order]:
        raise NotImplementedError("TODO(reto): find_by_user")
    async def find_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Order]:
        raise NotImplementedError("TODO(reto): find_by_date_range")