"""
Modelos de datos para la transformación y carga en MongoDB Atlas.
Define las estructuras de datos, esquemas de validación y decisiones de partición.
"""

from typing import Dict, List, Optional
from pydantic import BaseModel, Field, validator
from datetime import datetime
import re

class ProductModel(BaseModel):
    """
    Modelo de datos para productos en el inventario.
    La clave de partición sugerida es 'category' para optimizar consultas por categoría.
    """
    id: str = Field(..., description="Identificador único del producto")
    name: str = Field(..., min_length=1, max_length=100, description="Nombre del producto")
    price: float = Field(..., gt=0, description="Precio del producto en USD")
    stock: int = Field(..., ge=0, description="Cantidad disponible en inventario")
    category: str = Field(..., min_length=1, max_length=50, description="Categoría del producto")

    @validator('name')
    def name_must_be_alphanumeric(cls, v):
        if not re.match(r'^[a-zA-Z0-9\s\-_]+$', v):
            raise ValueError('El nombre solo puede contener caracteres alfanuméricos, espacios, guiones y guiones bajos')
        return v

    @validator('category')
    def category_must_be_normalized(cls, v):
        return v.lower().strip()

    class Config:
        schema_extra = {
            "example": {
                "id": "prod_123",
                "name": "Laptop Gamer",
                "price": 1299.99,
                "stock": 50,
                "category": "electronics"
            }
        }

class OrderModel(BaseModel):
    """
    Modelo de datos para órdenes de compra.
    La clave de partición sugerida es 'order_date' (por año-mes) para optimizar consultas por rango de fechas.
    """
    id: str = Field(..., description="Identificador único de la orden")
    user_id: str = Field(..., description="Identificador del usuario que realizó la orden")
    product_id: str = Field(..., description="Identificador del producto comprado")
    quantity: int = Field(..., gt=0, description="Cantidad de productos en la orden")
    order_date: datetime = Field(..., description="Fecha y hora de la orden")
    status: str = Field(default="pending", description="Estado de la orden")

    @validator('status')
    def status_must_be_valid(cls, v):
        valid_statuses = ["pending", "processing", "shipped", "delivered", "cancelled"]
        if v not in valid_statuses:
            raise ValueError(f"Estado debe ser uno de: {valid_statuses}")
        return v

    class Config:
        schema_extra = {
            "example": {
                "id": "ord_456",
                "user_id": "user_789",
                "product_id": "prod_123",
                "quantity": 2,
                "order_date": "2023-10-15T14:30:00Z",
                "status": "processing"
            }
        }

class PartitionKeyDecision(BaseModel):
    """
    Documenta la decisión de partición para una colección.
    Se almacena en la colección de metadatos para justificar las decisiones de diseño.
    """
    collection_name: str = Field(..., description="Nombre de la colección en MongoDB")
    partition_key: str = Field(..., description="Campo seleccionado como clave de partición")
    justification: str = Field(..., min_length=10, description="Justificación técnica de la elección")
    query_patterns: List[str] = Field(..., description="Patrones de consulta que optimiza esta partición")
    cardinality: str = Field(..., description="Cardinalidad estimada de la clave (alta/media/baja)")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Fecha de la decisión")

    class Config:
        schema_extra = {
            "example": {
                "collection_name": "products",
                "partition_key": "category",
                "justification": "Las consultas por categoría son frecuentes y la cardinalidad es media (20-30 categorías únicas). "
                                "Esto permite distribuir uniformemente los datos y evitar hotspots.",
                "query_patterns": ["find by category", "aggregate by category"],
                "cardinality": "media",
                "created_at": "2023-10-15T00:00:00Z"
            }
        }

class DataQualityRule(BaseModel):
    """
    Define reglas de calidad para validación de datos durante la carga.
    """
    rule_name: str = Field(..., description="Nombre único de la regla")
    collection_name: str = Field(..., description="Colección a la que aplica la regla")
    field_name: str = Field(..., description="Campo que valida la regla")
    validation_type: str = Field(..., description="Tipo de validación (range, regex, enum, etc.)")
    validation_params: Dict = Field(..., description="Parámetros de la validación")
    severity: str = Field(..., description="Severidad de la violación (critical, high, medium, low)")
    quarantine_collection: str = Field(..., description="Colección donde se envían registros que fallan la validación")

    class Config:
        schema_extra = {
            "example": {
                "rule_name": "product_price_positive",
                "collection_name": "products",
                "field_name": "price",
                "validation_type": "range",
                "validation_params": {"min": 0.01},
                "severity": "critical",
                "quarantine_collection": "products_quarantine"
            }
        }

def get_partition_key_suggestions() -> Dict[str, Dict]:
    """
    Devuelve sugerencias de claves de partición para cada colección basada en patrones de acceso.
    Estas sugerencias se usan para generar la documentación y validar las decisiones.
    """
    return {
        "products": {
            "suggested_key": "category",
            "alternatives": ["_id", "name"],
            "query_patterns": [
                "Consultas por categoría (ej: todos los electrónicos)",
                "Agregaciones por categoría (ej: stock total por categoría)"
            ],
            "cardinality": "media",
            "justification": "La categoría es un campo con cardinalidad media que se usa frecuentemente en filtros y agregaciones. "
                           "Distribuye bien los datos y evita hotspots."
        },
        "orders": {
            "suggested_key": "order_date",
            "alternatives": ["user_id", "product_id"],
            "query_patterns": [
                "Consultas por rango de fechas (ej: órdenes del último mes)",
                "Agregaciones por mes (ej: ventas mensuales)"
            ],
            "cardinality": "alta",
            "justification": "La fecha de orden permite particionar por año-mes, lo que optimiza consultas por rango de fechas "
                           "y distribuye uniformemente los datos a medida que crece el historial."
        }
    }

def validate_schema(collection_name: str, document: Dict) -> bool:
    """
    Valida un documento contra el esquema definido para su colección.
    """
    try:
        if collection_name == "products":
            ProductModel(**document)
        elif collection_name == "orders":
            OrderModel(**document)
        else:
            raise ValueError(f"Colección desconocida: {collection_name}")
        return True
    except Exception as e:
        print(f"Error de validación en {collection_name}: {str(e)}")
        return False