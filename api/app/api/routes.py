from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional
from datetime import datetime

from app.domain.models import Product, Order
from app.domain.ports import ProductRepository, OrderRepository
from app.application.services import OrderQueryService, OrderNotFoundError, InvalidQueryFilterError
from app.infrastructure.repositories import MongoProductRepository, MongoOrderRepository
from app.infrastructure.mongodb_client import MongoDBClient

router = APIRouter(prefix="/api", tags=["products", "orders"])

_mongodb_client: Optional[MongoDBClient] = None
_product_repository: Optional[ProductRepository] = None
_order_repository: Optional[OrderRepository] = None
_order_query_service: Optional[OrderQueryService] = None


def get_mongodb_client() -> MongoDBClient:
    global _mongodb_client
    if _mongodb_client is None:
        _mongodb_client = MongoDBClient()
    return _mongodb_client


def get_product_repository() -> ProductRepository:
    global _product_repository
    if _product_repository is None:
        client = get_mongodb_client()
        _product_repository = MongoProductRepository(client)
    return _product_repository


def get_order_repository() -> OrderRepository:
    global _order_repository
    if _order_repository is None:
        client = get_mongodb_client()
        _order_repository = MongoOrderRepository(client)
    return _order_repository


def get_order_query_service() -> OrderQueryService:
    global _order_query_service
    if _order_query_service is None:
        repo = get_order_repository()
        _order_query_service = OrderQueryService(repo)
    return _order_query_service


@router.get("/products", response_model=List[Product])
async def get_products(
    repository: ProductRepository = Depends(get_product_repository)
) -> List[Product]:
    """
    Retrieve all products from the database.
    Returns an empty list if no products exist.
    """
    try:
        products = await repository.get_all_products()
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving products: {str(e)}")


@router.get("/products/{product_id}", response_model=Product)
async def get_product_by_id(
    product_id: str,
    repository: ProductRepository = Depends(get_product_repository)
) -> Product:
    """
    Retrieve a specific product by its ID.
    Raises 404 if product not found.
    """
    if not product_id or not product_id.strip():
        raise HTTPException(status_code=400, detail="Product ID cannot be empty")
    
    try:
        product = await repository.get_product_by_id(product_id)
        if product is None:
            raise HTTPException(status_code=404, detail=f"Product with id '{product_id}' not found")
        return product
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving product: {str(e)}")


@router.get("/orders/user/{user_id}", response_model=List[Order])
async def get_orders_by_user(
    user_id: str,
    service: OrderQueryService = Depends(get_order_query_service)
) -> List[Order]:
    """
    Retrieve all orders for a specific user.
    Returns an empty list if no orders exist for the user.
    """
    if not user_id or not user_id.strip():
        raise HTTPException(status_code=400, detail="User ID cannot be empty")
    
    try:
        orders = await service.find_by_user(user_id)
        return orders
    except InvalidQueryFilterError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving orders: {str(e)}")


@router.get("/orders", response_model=List[Order])
async def get_orders_by_date_range(
    start_date: Optional[str] = Query(None, description="Start date in ISO format (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date in ISO format (YYYY-MM-DD)"),
    service: OrderQueryService = Depends(get_order_query_service)
) -> List[Order]:
    """
    Retrieve orders within a date range.
    Both start_date and end_date must be provided.
    Returns an empty list if no orders exist in the range.
    """
    if start_date is None or end_date is None:
        raise HTTPException(
            status_code=400, 
            detail="Both start_date and end_date query parameters are required"
        )
    
    try:
        start_dt = datetime.fromisoformat(start_date)
        end_dt = datetime.fromisoformat(end_date)
    except ValueError as e:
        raise HTTPException(
            status_code=400, 
            detail=f"Invalid date format. Use ISO format (YYYY-MM-DD): {str(e)}"
        )
    
    try:
        orders = await service.find_by_date_range(start_dt, end_dt)
        return orders
    except InvalidQueryFilterError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving orders: {str(e)}")