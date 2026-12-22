import pytest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock
from app.application.services import OrderQueryService, OrderNotFoundError, InvalidQueryFilterError
from app.domain.models import Order
from app.domain.ports import OrderRepository


class TestOrderQueryService:
    """Pruebas unitarias para OrderQueryService."""

    @pytest.fixture
    def mock_order_repository(self):
        """Crea un mock del repositorio de órdenes."""
        return AsyncMock(spec=OrderRepository)

    @pytest.fixture
    def order_query_service(self, mock_order_repository):
        """Crea una instancia del servicio con el repositorio mockeado."""
        return OrderQueryService(order_repository=mock_order_repository)

    @pytest.mark.asyncio
    async def test_find_by_user_returns_orders(self, order_query_service, mock_order_repository):
        """Verifica que find_by_user retorna las órdenes del usuario."""
        user_id = "user_123"
        expected_orders = [
            Order(id="order_1", user_id=user_id, product_id="prod_1", quantity=2, order_date=datetime.now()),
            Order(id="order_2", user_id=user_id, product_id="prod_2", quantity=1, order_date=datetime.now()),
        ]
        mock_order_repository.get_orders_by_user.return_value = expected_orders

        result = await order_query_service.find_by_user(user_id)

        assert len(result) == 2
        assert result[0].user_id == user_id
        assert result[1].user_id == user_id
        mock_order_repository.get_orders_by_user.assert_called_once_with(user_id)

    @pytest.mark.asyncio
    async def test_find_by_user_returns_empty_list_when_no_orders(self, order_query_service, mock_order_repository):
        """Verifica que find_by_user retorna lista vacía cuando no hay órdenes."""
        user_id = "user_nonexistent"
        mock_order_repository.get_orders_by_user.return_value = []

        result = await order_query_service.find_by_user(user_id)

        assert result == []
        mock_order_repository.get_orders_by_user.assert_called_once_with(user_id)

    @pytest.mark.asyncio
    async def test_find_by_date_range_returns_orders(self, order_query_service, mock_order_repository):
        """Verifica que find_by_date_range retorna las órdenes en el rango."""
        start_date = datetime(2023, 1, 1)
        end_date = datetime(2023, 12, 31)
        expected_orders = [
            Order(id="order_1", user_id="user_1", product_id="prod_1", quantity=1, order_date=datetime(2023, 6, 15)),
            Order(id="order_2", user_id="user_2", product_id="prod_2", quantity=3, order_date=datetime(2023, 8, 20)),
        ]
        mock_order_repository.get_orders_by_date_range.return_value = expected_orders

        result = await order_query_service.find_by_date_range(start_date, end_date)

        assert len(result) == 2
        mock_order_repository.get_orders_by_date_range.assert_called_once_with(start_date, end_date)

    @pytest.mark.asyncio
    async def test_find_by_date_range_returns_empty_list_when_no_orders(self, order_query_service, mock_order_repository):
        """Verifica que find_by_date_range retorna lista vacía cuando no hay órdenes."""
        start_date = datetime(2024, 1, 1)
        end_date = datetime(2024, 12, 31)
        mock_order_repository.get_orders_by_date_range.return_value = []

        result = await order_query_service.find_by_date_range(start_date, end_date)

        assert result == []
        mock_order_repository.get_orders_by_date_range.assert_called_once_with(start_date, end_date)

    @pytest.mark.asyncio
    async def test_find_by_date_range_raises_error_when_start_after_end(self, order_query_service):
        """Verifica que find_by_date_range lanza error cuando start_date > end_date."""
        start_date = datetime(2023, 12, 31)
        end_date = datetime(2023, 1, 1)

        with pytest.raises(InvalidQueryFilterError) as exc_info:
            await order_query_service.find_by_date_range(start_date, end_date)

        assert "start_date must be before end_date" in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_find_by_user_raises_error_for_empty_user_id(self, order_query_service):
        """Verifica que find_by_user lanza error para user_id vacío."""
        with pytest.raises(InvalidQueryFilterError) as exc_info:
            await order_query_service.find_by_user("")

        assert "user_id cannot be empty" in str(exc_info.value)

    @pytest.mark.asyncio
    async def test_find_by_user_raises_error_for_none_user_id(self, order_query_service):
        """Verifica que find_by_user lanza error para user_id None."""
        with pytest.raises(InvalidQueryFilterError):
            await order_query_service.find_by_user(None)

    @pytest.mark.asyncio
    async def test_find_by_date_range_raises_error_for_none_dates(self, order_query_service):
        """Verifica que find_by_date_range lanza error para fechas None."""
        with pytest.raises(InvalidQueryFilterError):
            await order_query_service.find_by_date_range(None, datetime.now())

        with pytest.raises(InvalidQueryFilterError):
            await order_query_service.find_by_date_range(datetime.now(), None)