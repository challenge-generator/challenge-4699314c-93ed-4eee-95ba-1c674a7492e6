import pytest
from datetime import datetime
from unittest.mock import AsyncMock, MagicMock, patch
from app.infrastructure.mongodb_client import MongoDBClient
from app.infrastructure.repositories import MongoProductRepository, MongoOrderRepository
from app.domain.models import Product, Order, Category, ProductUpdate
from app.domain.ports import ProductRepository, OrderRepository


class TestMongoProductRepository:
    """Pruebas de integración para MongoProductRepository."""

    @pytest.fixture
    def mock_mongodb_client(self):
        """Crea un mock del cliente MongoDB."""
        mock_client = MagicMock()
        mock_db = MagicMock()
        mock_collection = MagicMock()
        
        mock_client.__getitem__ = lambda self, key: mock_db
        mock_db.__getitem__ = lambda self, key: mock_collection
        mock_client.db = MagicMock(return_value=mock_db)
        
        client = MagicMock(spec=MongoDBClient)
        client.db.return_value = mock_db
        client.client.return_value = mock_client
        
        return client

    @pytest.fixture
    def product_repository(self, mock_mongodb_client):
        """Crea una instancia del repositorio de productos."""
        return MongoProductRepository(mongodb_client=mock_mongodb_client)

    @pytest.mark.asyncio
    async def test_get_all_products_returns_product_list(self, product_repository, mock_mongodb_client):
        """Verifica que get_all_products retorna la lista de productos."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_cursor = MagicMock()
        mock_cursor.to_list.return_value = [
            {"id": "prod_1", "name": "Laptop", "price": 999.99, "stock": 10, "category": "electronics"},
            {"id": "prod_2", "name": "Shirt", "price": 29.99, "stock": 100, "category": "clothing"},
        ]
        mock_collection.find.return_value = mock_cursor

        result = await product_repository.get_all_products()

        assert len(result) == 2
        assert result[0].name == "Laptop"
        assert result[1].name == "Shirt"

    @pytest.mark.asyncio
    async def test_get_product_by_id_returns_product(self, product_repository, mock_mongodb_client):
        """Verifica que get_product_by_id retorna el producto correcto."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.find_one.return_value = {
            "id": "prod_123",
            "name": "Wireless Headphones",
            "price": 99.99,
            "stock": 50,
            "category": "electronics"
        }

        result = await product_repository.get_product_by_id("prod_123")

        assert result is not None
        assert result.id == "prod_123"
        assert result.name == "Wireless Headphones"

    @pytest.mark.asyncio
    async def test_get_product_by_id_returns_none_when_not_found(self, product_repository, mock_mongodb_client):
        """Verifica que get_product_by_id retorna None cuando no existe."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.find_one.return_value = None

        result = await product_repository.get_product_by_id("nonexistent")

        assert result is None

    @pytest.mark.asyncio
    async def test_create_product_inserts_and_returns(self, product_repository, mock_mongodb_client):
        """Verifica que create_product inserta y retorna el producto."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.insert_one.return_value = MagicMock(inserted_id="prod_new")

        product = Product(
            id="prod_new",
            name="New Product",
            price=49.99,
            stock=25,
            category=Category.HOME
        )

        result = await product_repository.create_product(product)

        assert result.id == "prod_new"
        assert result.name == "New Product"
        mock_collection.insert_one.assert_called_once()

    @pytest.mark.asyncio
    async def test_update_product_modifies_and_returns(self, product_repository, mock_mongodb_client):
        """Verifica que update_product modifica y retorna el producto actualizado."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.find_one_and_update.return_value = {
            "id": "prod_123",
            "name": "Updated Product",
            "price": 79.99,
            "stock": 30,
            "category": "electronics"
        }

        update_data = ProductUpdate(name="Updated Product", price=79.99, stock=30)
        result = await product_repository.update_product("prod_123", update_data)

        assert result is not None
        assert result.name == "Updated Product"
        mock_collection.find_one_and_update.assert_called_once()

    @pytest.mark.asyncio
    async def test_delete_product_returns_true_on_success(self, product_repository, mock_mongodb_client):
        """Verifica que delete_product retorna True cuando elimina."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.delete_one.return_value = MagicMock(deleted_count=1)

        result = await product_repository.delete_product("prod_123")

        assert result is True
        mock_collection.delete_one.assert_called_once_with({"id": "prod_123"})

    @pytest.mark.asyncio
    async def test_delete_product_returns_false_when_not_found(self, product_repository, mock_mongodb_client):
        """Verifica que delete_product retorna False cuando no existe."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["products"]
        mock_collection.delete_one.return_value = MagicMock(deleted_count=0)

        result = await product_repository.delete_product("nonexistent")

        assert result is False


class TestMongoOrderRepository:
    """Pruebas de integración para MongoOrderRepository."""

    @pytest.fixture
    def mock_mongodb_client(self):
        """Crea un mock del cliente MongoDB."""
        client = MagicMock(spec=MongoDBClient)
        mock_db = MagicMock()
        client.db.return_value = mock_db
        return client

    @pytest.fixture
    def order_repository(self, mock_mongodb_client):
        """Crea una instancia del repositorio de órdenes."""
        return MongoOrderRepository(mongodb_client=mock_mongodb_client)

    @pytest.mark.asyncio
    async def test_get_orders_by_user_returns_orders(self, order_repository, mock_mongodb_client):
        """Verifica que get_orders_by_user retorna las órdenes del usuario."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["orders"]
        mock_cursor = MagicMock()
        mock_cursor.to_list.return_value = [
            {"id": "order_1", "user_id": "user_123", "product_id": "prod_1", "quantity": 2, "order_date": datetime.now()},
            {"id": "order_2", "user_id": "user_123", "product_id": "prod_2", "quantity": 1, "order_date": datetime.now()},
        ]
        mock_collection.find.return_value = mock_cursor

        result = await order_repository.get_orders_by_user("user_123")

        assert len(result) == 2
        assert result[0].user_id == "user_123"
        mock_collection.find.assert_called_once_with({"user_id": "user_123"})

    @pytest.mark.asyncio
    async def test_get_orders_by_date_range_returns_orders(self, order_repository, mock_mongodb_client):
        """Verifica que get_orders_by_date_range retorna las órdenes en el rango."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["orders"]
        mock_cursor = MagicMock()
        mock_cursor.to_list.return_value = [
            {"id": "order_1", "user_id": "user_1", "product_id": "prod_1", "quantity": 1, "order_date": datetime(2023, 6, 15)},
        ]
        mock_collection.find.return_value = mock_cursor

        start_date = datetime(2023, 1, 1)
        end_date = datetime(2023, 12, 31)
        result = await order_repository.get_orders_by_date_range(start_date, end_date)

        assert len(result) == 1
        mock_collection.find.assert_called_once()

    @pytest.mark.asyncio
    async def test_create_order_inserts_and_returns(self, order_repository, mock_mongodb_client):
        """Verifica que create_order inserta y retorna la orden."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["orders"]
        mock_collection.insert_one.return_value = MagicMock(inserted_id="order_new")

        order = Order(
            id="order_new",
            user_id="user_123",
            product_id="prod_456",
            quantity=3,
            order_date=datetime.now()
        )

        result = await order_repository.create_order(order)

        assert result.id == "order_new"
        mock_collection.insert_one.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_order_by_id_returns_order(self, order_repository, mock_mongodb_client):
        """Verifica que get_order_by_id retorna la orden correcta."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["orders"]
        mock_collection.find_one.return_value = {
            "id": "order_123",
            "user_id": "user_456",
            "product_id": "prod_789",
            "quantity": 5,
            "order_date": datetime.now()
        }

        result = await order_repository.get_order_by_id("order_123")

        assert result is not None
        assert result.id == "order_123"

    @pytest.mark.asyncio
    async def test_get_order_by_id_returns_none_when_not_found(self, order_repository, mock_mongodb_client):
        """Verifica que get_order_by_id retorna None cuando no existe."""
        mock_db = mock_mongodb_client.db.return_value
        mock_collection = mock_db["orders"]
        mock_collection.find_one.return_value = None

        result = await order_repository.get_order_by_id("nonexistent")

        assert result is None