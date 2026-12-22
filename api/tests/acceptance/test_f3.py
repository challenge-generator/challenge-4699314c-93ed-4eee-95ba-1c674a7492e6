import pytest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock
from typing import List

from app.domain.models import Order
from app.domain.ports import OrderRepository
from app.application.services import OrderQueryService


class OrderNotFoundError(Exception):
    pass


class InvalidQueryFilterError(Exception):
    pass


class MockOrderRepository(OrderRepository):
    def __init__(self, orders: List[Order] = None):
        self._orders = orders or []
    
    async def get_orders_by_user(self, user_id: str) -> List[Order]:
        return [o for o in self._orders if o.user_id == user_id]
    
    async def get_orders_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Order]:
        return [o for o in self._orders if start_date <= o.order_date <= end_date]
    
    async def create_order(self, order: Order) -> Order:
        self._orders.append(order)
        return order
    
    async def get_order_by_id(self, order_id: str) -> Order:
        for o in self._orders:
            if o.id == order_id:
                return o
        return None


@pytest.mark.asyncio
async def test_consulta_por_clave_de_particion():
    orders = [
        Order(id="order_1", user_id="user123", product_id="prod_1", quantity=2, order_date=datetime(2023, 10, 15)),
        Order(id="order_2", user_id="user123", product_id="prod_2", quantity=1, order_date=datetime(2023, 10, 16)),
        Order(id="order_3", user_id="user456", product_id="prod_1", quantity=3, order_date=datetime(2023, 10, 15)),
    ]
    repository = MockOrderRepository(orders)
    service = OrderQueryService(repository)
    
    result = await service.find_by_user("user123")
    
    assert len(result) == 2
    assert all(o.user_id == "user123" for o in result)
    assert result[0].id == "order_1"
    assert result[1].id == "order_2"


@pytest.mark.asyncio
async def test_consulta_con_filtro_compuesto():
    orders = [
        Order(id="order_1", user_id="user123", product_id="prod_1", quantity=2, order_date=datetime(2023, 10, 15)),
        Order(id="order_2", user_id="user123", product_id="prod_2", quantity=1, order_date=datetime(2023, 10, 20)),
        Order(id="order_3", user_id="user456", product_id="prod_1", quantity=3, order_date=datetime(2023, 10, 25)),
    ]
    repository = MockOrderRepository(orders)
    service = OrderQueryService(repository)
    
    result = await service.find_by_date_range(datetime(2023, 10, 1), datetime(2023, 10, 31))
    
    assert len(result) == 3


@pytest.mark.asyncio
async def test_falla_con_usuario_inexistente():
    orders = [
        Order(id="order_1", user_id="user123", product_id="prod_1", quantity=2, order_date=datetime(2023, 10, 15)),
    ]
    repository = MockOrderRepository(orders)
    service = OrderQueryService(repository)
    
    with pytest.raises(OrderNotFoundError):
        await service.find_by_user("user999")


@pytest.mark.asyncio
async def test_falla_con_filtro_invalido():
    orders = [
        Order(id="order_1", user_id="user123", product_id="prod_1", quantity=2, order_date=datetime(2023, 10, 15)),
    ]
    repository = MockOrderRepository(orders)
    service = OrderQueryService(repository)
    
    with pytest.raises(InvalidQueryFilterError):
        await service.find_by_date_range(datetime(2023, 12, 1), datetime(2023, 10, 1))