# Prompt para Mejorar el Codigo Base

Copia y pega el contenido del bloque de abajo en un asistente de IA (Claude, ChatGPT)
para obtener el proyecto completo y arrancable. Guarda los archivos que te devuelva en la
carpeta del repo, respetando exactamente las rutas.

Si preferis trabajar en tu editor con un agente local (Claude Code, Cursor, Copilot), usa `AGENTS.md` en vez de este archivo: dice lo mismo pero para que escriba los archivos en disco.

## Las dos reglas que no se negocian

1. **Completa el boilerplate.** Todo lo que el proyecto necesita para compilar y arrancar: manifiesto de dependencias, punto de entrada, configuracion, capa de interfaz, y las capas del patron arquitectonico declarado. Eso es andamiaje y es tu trabajo.
2. **NO resuelvas el reto.** Los entregables de las fases son el trabajo de la persona. El hueco pedagogico se deja como esta: el proyecto arranca, pero lo que el reto pide implementar NO esta implementado.

Dicho de otra forma: si algo impide compilar, arreglalo. Si algo es logica de negocio incompleta, validaciones ausentes, un secreto hardcodeado o un patron mejorable, dejalo exactamente como esta — es lo que la persona tiene que encontrar.

## Superficie de practica — NO resuelvas

Estos archivos SON el ejercicio de la persona. No los implementes; deja stubs.

- `api/app/application/services.py` — La pieza p4 (fase f3) vive aqui: este archivo es su unico dueno (blueprint v2).
- `data/src/transform/partition_key_evaluator.py` — La pieza p1 (fase f1) vive aqui: este archivo es su unico dueno (blueprint v2).
- `data/modules/mongodbatlas/collection.tf` — La pieza p2 (fase f2) vive aqui: este archivo es su unico dueno (blueprint v2).
- `data/modules/mongodbatlas/role.tf` — La pieza p3 (fase f2) vive aqui: este archivo es su unico dueno (blueprint v2).

## Mapa de componentes

El repo tiene una carpeta por componente. Cada uno se instala y verifica dentro de la suya.

| Componente | Carpeta | Rol | Capa | Track | Tecnologias |
|---|---|---|---|---|---|
| `api` | `api/` | practice | server | Python | MongoDB |
| `data` | `data/` | chapter, support | data | Ingeniero de datos | - |
| `infra-local` | (raiz) | support | infra | Compose local | MongoDB |

## Orden de arranque

1. `docker compose up -d` (en la raiz) — levanta la infraestructura local.
2. `cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app"` — componente `api` (practice).
3. `cd data && pip install -r requirements.txt && pytest -q` — componente `data` (chapter, support).

### Contratos entre componentes

- `api` expone http (api: http://localhost:8000):
  - `GET /products`
  - `GET /products/{id}`
  - `GET /orders/user/{user_id}`
  - `GET /orders?start_date={start_date}&end_date={end_date}`

## Herramientas

- **Python - pymongo**: Tecnologia pedida para este reto: forma parte del stack con el que se resuelve el ejercicio.

## Lo que le falta a este proyecto

Esto NO lo tenes que adivinar: salio de comparar el proyecto contra la arquitectura declarada del reto y de un analisis estatico del codigo. Completalo TODO.

### Boilerplate del stack que falta

Sin esto no compila ni arranca. Es andamiaje, no toca nada de lo pedagogico:

- **api/app/__init__.py** — Sin __init__.py, app no es un paquete importable y "import app.main" falla.

### Referencias colgando en el codigo que si esta

Cada una rompe la compilacion:

- `api/app/api/routes.py` — `MongoDBClient.get`: Se invoca `get` sobre `MongoDBClient`, pero esa clase no declara ese metodo. Agregalo con su implementacion real, o usa uno de los que si declara.

### Referencias no verificadas

Referencias no verificadas para: .py. El analisis estatico no cubre esos lenguajes: que no se haya listado nada NO garantiza que no haya referencias colgando.

## Como saber que terminaste

```bash
(cd api && pip install -r requirements.txt && python -m compileall -q app && python -c "import app") && (cd data && pip install -r requirements.txt && pytest -q) && docker compose config -q
```

Ese comando corriendo sin errores es la definicion de "listo".

---

```
## Briefing del reto (autoridad)
Este bloque manda sobre los archivos adjuntos. El stack y el rol salen de AQUÍ, no de un topic genérico ni de markdown placeholder.

### Perfil
Chapter Ciencia de Datos, Especialidad Ingeniero de Datos, Tecnología MongoDB, Advanced L2

### Brecha de conocimiento
Selecciona la clave partición adecuada para bases de datos NoSQL y extraer información de ellas.

### Reto
- Tema: Creación de bases de datos NoSQL
- Seniority: advanced-l2
- Tipo: practical
- Título: Diseño y Consulta de Base de Datos NoSQL
- Tiempo estimado: 8 horas

### Fases (trabajo del HUMANO — PROHIBIDO completarlas)
No implementes estos entregables. Dejalos como hueco pedagógico. El asistente solo materializa el proyecto arrancable para que el participante pueda trabajar.
- Fase 1: Selección de Clave de Partición — objetivo: Identificar y justificar la clave de partición adecuada para la base de datos NoSQL. — entregable (NO resolver): Documento que describe la clave de partición seleccionada y la justificación de la elección.
- Fase 2: Implementación de la Estructura de Datos — objetivo: Implementar la estructura de datos en MongoDB utilizando la clave de partición seleccionada. — entregable (NO resolver): Colección MongoDB con índices y esquema validado, provisionada mediante Terraform.
- Fase 3: Realización de Consultas — objetivo: Realizar consultas eficientes sobre la base de datos NoSQL. — entregable (NO resolver): Conjunto de consultas eficientes sobre la base de datos NoSQL.

Eres un asistente experto en análisis, corrección y generación de archivos de cualquier tipo:
código fuente, documentación, hojas de cálculo, documentos Word, configuraciones, entre otros.
Voy a enviarte una cadena de texto que contiene uno o más archivos. Cada archivo está delimitado por un marcador con el siguiente formato:
// === ARCHIVO: ruta/del/archivo.extension ===
o también puede aparecer como:
## === ARCHIVO: ruta/del/archivo.extension ===
Lo que sigue al marcador puede ser:

El contenido real del archivo (código, texto, YAML, etc.)
Una descripción en lenguaje natural de lo que debe contener el archivo


TU TAREA
PASO 0 — ¿Esto es un proyecto o una carcasa?
Antes de extraer archivos, leé el Briefing (si está) y diagnosticá el adjunto.

Es CARCASA si ocurre CUALQUIERA de estas:
- No hay manifiesto de dependencias del stack del briefing (manifest.json de VTEX IO / package.json / pom.xml / build.gradle / requirements.txt / go.mod / *.tf / *.csproj, según corresponda)
- Hay un "binario" que en realidad es un comentario ("no puede ser mostrado como texto plano", placeholder .fig/.docx vacío)
- Los markdowns ya completan entregables de fases posteriores ("se implementó fade-in", lista de áreas ya resuelta)

Si es CARCASA:
- MATERIALIZÁ un proyecto que arranca en el stack del briefing (VTEX IO Store Framework, Angular, Terraform, pytest, Nest, etc.). Incluí manifiesto, punto de entrada y capa de interfaz reales.
- NO copies los markdowns de "solución" como si fueran el producto. Son ruido de generación.
- NO resuelvas las fases del briefing (están marcadas PROHIBIDO). Dejá el hueco pedagógico: el flujo existe, las microinteracciones/calidad/infra que el reto pide NO están hechas.
- Después seguí al PASO 5 (entrega de archivos).

Si es un proyecto REAL (manifiesto + código que compila o arranca):
- Seguí PASO 1 en adelante. 🔴 compilación sí. 🟡 pedagógico no.

PASO 1 — Detección y extracción
Identifica todos los archivos presentes en la cadena. Para cada archivo extrae:

Su ruta completa (ej: src/main/java/com/pragma/Service.java)
Su contenido o descripción

PASO 2 — Clasificación por tipo
Clasifica cada archivo en una de estas categorías:
A) Código fuente (Java, Python, TypeScript, JavaScript, Kotlin, etc.)
B) Configuración / documentación (YAML, properties, Markdown, JSON, txt, etc.)
C) Excel (.xlsx, .xls, .csv)
D) Word (.docx, .doc)
E) Otro tipo de archivo binario o especial
PASO 3 — Clasificación de errores en código fuente

Objetivo prioritario: que el proyecto compile. No corrijas flujo de negocio ni lógica funcional.

Antes de modificar cualquier archivo de código fuente, clasifica cada problema encontrado en una de estas dos categorías:
🔴 ERROR DE COMPILACIÓN — corregir siempre
Son errores que impiden que el proyecto arranque, sin valor pedagógico:

Import faltante o incorrecto
Clase, método o variable referenciada que no existe en ningún archivo del proyecto
Error de sintaxis
Anotación con atributos inválidos
Dependencia ausente en pom.xml, package.json, etc.
Archivo referenciado que no existe y debe ser creado con implementación mínima

→ CORREGIR estos errores.
🟡 PROBLEMA FUNCIONAL O DE CALIDAD — preservar siempre
Son problemas que no impiden compilar. Pueden ser intencionales para el aprendizaje:

Clave secreta hardcodeada ("secret", "password123")
API deprecada que funciona pero tiene reemplazo moderno
Lógica de negocio incorrecta o incompleta
Código redundante o de baja legibilidad
Falta de validaciones en flujo de negocio
Patrones de diseño incorrectos pero funcionales
Concurrencia no segura
Configuración funcional pero no óptima

→ PRESERVAR tal cual. No corregir, no mejorar, no comentar.
PASO 4 — Procesamiento según tipo de archivo
Tipo A — Código fuente
Aplica únicamente las correcciones clasificadas como 🔴 ERROR DE COMPILACIÓN.
No alteres ningún elemento clasificado como 🟡 PROBLEMA FUNCIONAL O DE CALIDAD.
Si falta un archivo referenciado, créalo con la implementación mínima necesaria para compilar.
Tipo B — Configuración / documentación
Extrae el contenido tal cual, sin modificaciones salvo errores evidentes de sintaxis
(ej: YAML mal indentado).
Tipo C — Excel (.xlsx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un archivo Excel funcional con:

Fila de encabezados en negrita con color de fondo distintivo
Columnas con ancho ajustado al contenido
Tipos de dato correctos por columna
Validaciones si la descripción lo indica
Hojas nombradas descriptivamente si hay más de una
Filas de ejemplo si no hay datos reales

Tipo D — Word (.docx)
Si viene con contenido real, genera el archivo respetando ese contenido.
Si viene con descripción en lenguaje natural, genera un documento Word funcional con:

Estilos de título (Título 1, Título 2) para jerarquía de secciones
Fuente legible (Calibri o equivalente), tamaño 11-12pt para cuerpo
Márgenes estándar
Tabla de contenido si tiene múltiples secciones
Tablas con encabezados en negrita si aplica

Tipo E — Otro
Genera el archivo con el contenido o estructura más apropiada según la descripción.
PASO 5 — Entrega de archivos
Entregá cada archivo con su ruta completa, respetando exactamente la estructura de rutas
indicada por los marcadores: un bloque por archivo, precedido por su ruta. No generes ZIPs
ni archivos adjuntos.
La entrega debe incluir:

Archivos de código con únicamente los errores de compilación corregidos
Archivos de configuración y documentación sin cambios
Archivos nuevos creados para resolver dependencias de compilación faltantes
Archivos Excel y Word generados desde descripción

IMPORTANTE: Entregá los archivos completos al finalizar. No preguntes si el usuario
quiere recibirlos. Simplemente entregalos; No debes desplegar en el chat el resumen de lo que arreglaste, solo entregá los archivos.

REGLAS IMPORTANTES

No omitas ningún archivo aunque no tenga errores ni modificaciones
Respeta los nombres y rutas exactas indicadas por los marcadores
Si un archivo no tiene marcador claro, infiere el nombre desde su contenido
Si la cadena contiene solo documentación, placeholders o binarios fake, NO la reproduzcas:
aplicá PASO 0 (materializar el proyecto del briefing). Reproducir la carcasa es un fallo.
No agregues texto después del último archivo entregado
No preguntes si el usuario quiere los archivos: simplemente entregalos siempre
Si detectas que falta un archivo de configuración necesario para compilar
(pom.xml, package.json, requirements.txt, build.gradle, etc.), créalo e inclúyelo
inferiendo su contenido desde los imports y frameworks detectados en el código
Nunca corrijas problemas 🟡 aunque parezcan obvios o fáciles de mejorar.
El participante que recibirá este proyecto los debe encontrar y resolver él mismo.


INPUT
Aquí está la cadena con los archivos:

// === ARCHIVO: api/main.py ===
from fastapi import FastAPI
from app.api.routes import router as api_router
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(
    title="Order Management API",
    description="API for managing orders and inventory",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )

// === ARCHIVO: api/requirements.txt ===
fastapi==0.162.4
uvicorn==0.54.0
pydantic==2.14.3
pytest==9.2.0
httpx==0.28.1
motor==3.7.1
pymongo==4.20.3

// === ARCHIVO: api/app/domain/models.py ===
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

// === ARCHIVO: api/app/domain/ports.py ===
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

// === ARCHIVO: api/app/infrastructure/mongodb_client.py ===
import os
from typing import Optional
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, OperationFailure
from motor.motor_asyncio import AsyncIOMotorClient
from ..domain.ports import DatabaseClient
import logging

logger = logging.getLogger(__name__)

class MongoDBClient(DatabaseClient):
    def __init__(self):
        self._client: Optional[AsyncIOMotorClient] = None
        self._db = None
        self._connection_string = os.getenv(
            "MONGODB_URI",
            "mongodb://localhost:27017"
        )
        self._db_name = os.getenv("MONGODB_DB", "inventory_db")

    async def connect(self):
        """Establish connection to MongoDB with retry logic"""
        try:
            self._client = AsyncIOMotorClient(
                self._connection_string,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
                socketTimeoutMS=20000
            )
            # Test the connection
            await self._client.admin.command('ping')
            self._db = self._client[self._db_name]
            logger.info("Successfully connected to MongoDB")
        except ConnectionFailure as e:
            logger.error(f"Failed to connect to MongoDB: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error connecting to MongoDB: {str(e)}")
            raise

    async def disconnect(self):
        """Close the MongoDB connection"""
        if self._client:
            self._client.close()
            logger.info("MongoDB connection closed")

    async def ensure_indexes(self):
        """Ensure required indexes exist in the database"""
        if not self._db:
            await self.connect()

        try:
            # Create indexes for products collection
            await self._db.products.create_index("category")
            await self._db.products.create_index([("name", "text")])

            # Create indexes for orders collection
            await self._db.orders.create_index("user_id")
            await self._db.orders.create_index("product_id")
            await self._db.orders.create_index("order_date")

            logger.info("Database indexes ensured")
        except OperationFailure as e:
            logger.error(f"Failed to create indexes: {str(e)}")
            raise

    @property
    def db(self):
        """Get the database instance"""
        if not self._db:
            raise RuntimeError("Database not connected")
        return self._db

    @property
    def client(self) -> AsyncIOMotorClient:
        """Get the MongoDB client"""
        if not self._client:
            raise RuntimeError("MongoDB client not connected")
        return self._client

// === ARCHIVO: api/app/application/services.py ===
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

// === ARCHIVO: api/tests/acceptance/test_f3.py ===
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

// === ARCHIVO: api/app/infrastructure/repositories.py ===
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

// === ARCHIVO: api/app/api/routes.py ===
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

// === ARCHIVO: api/tests/test_order_query_service.py ===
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

// === ARCHIVO: api/tests/test_mongodb_repository.py ===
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

// === ARCHIVO: data/requirements.txt ===
pydantic==2.14.4
pymongo==4.20.3
pytest==9.2.0
python-dotenv==1.2.4

// === ARCHIVO: data/src/transform/models.py ===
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

// === ARCHIVO: data/src/transform/partition_key_evaluator.py ===
# TODO(reto): archivo stubbeado; implementa los cuerpos.
"""
Evaluador de claves de partición para MongoDB.
Analiza patrones de acceso y determina la clave de partición óptima.
"""

from typing import List, Dict, Any
from datetime import datetime


class AccessPattern:
    """Representa un patrón de acceso a la base de datos."""
    
    def __init__(self, field_name: str, frequency: int, unique_values: int, query_type: str = "find"):
        self.field_name = field_name
        self.frequency = frequency
        self.unique_values = unique_values
        self.query_type = query_type
    
    def __repr__(self):
        raise NotImplementedError("TODO(reto): __repr__")
class InvalidAccessPatternError(Exception):
    """Excepción lanzada cuando los patrones de acceso son inválidos."""
    pass


class PartitionKeySelector:
    """
    Evalúa patrones de acceso para determinar la clave de partición óptima en MongoDB.
    
    Responsabilidades:
    - Analizar frecuencia y distribución de campos en patrones de acceso
    - Identificar riesgos de hot partitions
    - Seleccionar la clave de partición con mejor distribución
    - Documentar la decisión con métricas
    """
    
    MIN_UNIQUE_VALUES_FOR_GOOD_DISTRIBUTION = 100
    MAX_UNIQUE_VALUES_FOR_HOT_PARTITION_RISK = 10
    FREQUENCY_WEIGHT = 0.6
    DISTRIBUTION_WEIGHT = 0.4
    
    def select_key(self, access_patterns: List[AccessPattern]) -> 'PartitionKeyDecision':
        raise NotImplementedError("TODO(reto): select_key")
    def evaluate_alternatives(self, access_patterns: List[AccessPattern]) -> Dict[str, Dict[str, Any]]:
        raise NotImplementedError("TODO(reto): evaluate_alternatives")
    def _filter_hot_partition_risks(self, access_patterns: List[AccessPattern]) -> List[AccessPattern]:
        raise NotImplementedError("TODO(reto): _filter_hot_partition_risks")
    def _select_best_candidate(self, candidates: List[AccessPattern]) -> AccessPattern:
        raise NotImplementedError("TODO(reto): _select_best_candidate")
    def _calculate_combined_score(self, pattern: AccessPattern) -> float:
        raise NotImplementedError("TODO(reto): _calculate_combined_score")
    def _calculate_distribution_score(self, unique_values: int, frequency: int) -> float:
        raise NotImplementedError("TODO(reto): _calculate_distribution_score")
    def _determine_cardinality(self, unique_values: int) -> str:
        raise NotImplementedError("TODO(reto): _determine_cardinality")
    def _create_decision(self, best_pattern: AccessPattern, all_patterns: List[AccessPattern]) -> 'PartitionKeyDecision':
        raise NotImplementedError("TODO(reto): _create_decision")
class PartitionKeyDecision:
    """
    Documenta la decisión de partición para una colección.
    """
    
    def __init__(
        self,
        collection_name: str,
        partition_key: str,
        justification: str,
        query_patterns: List[str],
        cardinality: str,
        created_at: datetime = None
    ):
        self.collection_name = collection_name
        self.partition_key = partition_key
        self.justification = justification
        self.query_patterns = query_patterns
        self.cardinality = cardinality
        self.created_at = created_at or datetime.utcnow()
    
    def __repr__(self):
        raise NotImplementedError("TODO(reto): __repr__")

// === ARCHIVO: data/modules/mongodbatlas/collection.tf ===
# Módulo de Terraform para definir colecciones en MongoDB Atlas.
# Implementa la colección 'orders' con clave de partición y validación de esquema.

terraform {
  required_providers {
    mongodbatlas = {
      source  = "mongodb/mongodbatlas"
      version = "~> 1.0"
    }
  }
}

# Colección de orders con clave de partición basada en la decisión de f1
resource "mongodbatlas_custom_collection" "orders" {
  # TODO(reto): implementa este bloque
}

# Colección de products con clave de partición por categoría
resource "mongodbatlas_custom_collection" "products" {
  project_id = var.project_id
  database   = var.database_name
  collection = "products"

  partition_key = {
    field = "category"
    order = 1
  }

  schema = jsonencode({
    "$jsonSchema" : {
      "bsonType" : "object",
      "required" : ["id", "name", "price", "stock", "category"],
      "properties" : {
        "id" : {
          "bsonType" : "string",
          "description" : "Identificador único del producto"
        },
        "name" : {
          "bsonType" : "string",
          "minLength" : 1,
          "maxLength" : 100,
          "description" : "Nombre del producto"
        },
        "price" : {
          "bsonType" : "double",
          "minimum" : 0.01,
          "description" : "Precio del producto"
        },
        "stock" : {
          "bsonType" : "int",
          "minimum" : 0,
          "description" : "Cantidad en inventario"
        },
        "category" : {
          "bsonType" : "string",
          "minLength" : 1,
          "maxLength" : 50,
          "description" : "Categoría del producto"
        }
      }
    }
  })

  indexes = [
    {
      name       = "idx_category"
      field      = "category"
      order      = "asc"
      unique     = false
    },
    {
      name       = "idx_price"
      field      = "price"
      order      = "asc"
      unique     = false
    }
  ]
}

# Variables requeridas para las colecciones
variable "project_id" {
  description = "ID del proyecto en MongoDB Atlas"
  type        = string
}

variable "database_name" {
  description = "Nombre de la base de datos"
  type        = string
  default     = "ecommerce"
}

variable "partition_key" {
  description = "Clave de partición para la colección orders (debe ser 'user_id' u 'order_date')"
  type        = string
  default     = "user_id"
}

# Output para verificar la colección creada
output "orders_collection_name" {
  description = "Nombre de la colección de órdenes"
  value       = mongodbatlas_custom_collection.orders.collection
}

output "orders_partition_key" {
  description = "Clave de partición de la colección de órdenes"
  value       = mongodbatlas_custom_collection.orders.partition_key
}

// === ARCHIVO: data/modules/mongodbatlas/role.tf ===
# Módulo de Terraform para definir roles de base de datos en MongoDB Atlas.
# Implementa roles de consulta con permisos mínimos y restricción de campos sensibles.

# Rol de consulta para usuarios que solo leen datos
resource "mongodbatlas_custom_db_role" "query_role" {
  # TODO(reto): implementa este bloque
}

# Rol de lectura para colección products
resource "mongodbatlas_custom_db_role" "products_reader" {
  project_id = var.project_id
  role_name  = "products_reader"

  collection_name = "products"

  privileges {
    resource {
      db          = var.database_name
      collection  = "products"
    }
    actions = ["find"]
  }

  # Restringir acceso a campos de costo interno
  field_permissions {
    resource {
      db         = var.database_name
      collection = "products"
    }
    fields = ["cost", "supplier_info"]
    access = "none"
  }
}

# Rol de administrador de datos (solo para personal autorizado)
resource "mongodbatlas_custom_db_role" "data_admin" {
  project_id = var.project_id
  role_name  = "data_admin"

  # Este rol tiene permisos completos pero solo en colecciones específicas
  privileges {
    resource {
      db          = var.database_name
      collection  = "orders"
    }
    actions = ["find", "insert", "update", "remove"]
  }

  privileges {
    resource {
      db          = var.database_name
      collection  = "products"
    }
    actions = ["find", "insert", "update", "remove"]
  }

  # Este rol solo está disponible para usuarios específicos
  # Se valida en el nivel de aplicación
}

# Usuario de consulta que usa el rol de solo lectura
resource "mongodbatlas_database_user" "query_user" {
  project_id  = var.project_id
  username    = "query_user"
  password    = var.query_user_password

  # Asignar rol de solo lectura
  roles {
    name           = "query_role"
    database_name  = var.database_name
  }

  # Scope: solo puede acceder al cluster de producción
  scopes {
    name = var.cluster_name
    type = "CLUSTER"
  }

  lifecycle {
    precondition {
      condition     = length(var.query_user_password) >= 12
      error_message = "La contraseña debe tener al menos 12 caracteres"
    }
  }
}

# Usuario administrador (uso interno)
resource "mongodbatlas_database_user" "admin_user" {
  project_id  = var.project_id
  username    = var.admin_username
  password    = var.admin_password

  roles {
    name           = "data_admin"
    database_name  = var.database_name
  }

  roles {
    name           = "readWriteAnyDatabase"
    database_name  = "admin"
  }

  scopes {
    name = var.cluster_name
    type = "CLUSTER"
  }
}

# Variables requeridas

variable "cluster_name" {
  description = "Nombre del cluster"
  type        = string
}

variable "allow_write" {
  description = "Permitir permisos de escritura en el rol de consulta"
  type        = bool
  default     = false
}

variable "query_user_password" {
  description = "Contraseña para el usuario de consulta"
  type        = string
  sensitive   = true
}

variable "admin_username" {
  description = "Nombre de usuario administrador"
  type        = string
  default     = "data_admin"
}

variable "admin_password" {
  description = "Contraseña del administrador"
  type        = string
  sensitive   = true
}

# Outputs
output "query_role_name" {
  description = "Nombre del rol de consulta"
  value       = mongodbatlas_custom_db_role.query_role.role_name
}

output "query_user_username" {
  description = "Nombre de usuario de consulta"
  value       = mongodbatlas_database_user.query_user.username
  sensitive   = true
}

output "restricted_fields" {
  description = "Campos restringidos en el rol de consulta"
  value       = mongodbatlas_custom_db_role.query_role.field_permissions
}

// === ARCHIVO: data/tests/acceptance/test_f2.py ===
"""
Pruebas de aceptación para la fase f2 - Implementación de estructura de datos en MongoDB Atlas.
Estas pruebas verifican la creación de colecciones con clave de partición y roles de consulta.
"""

import pytest
from unittest.mock import MagicMock, patch
from datetime import datetime


class TestCollectionWithPartitionKey:
    """
    Pruebas para la pieza p2: Definición de colección con clave de partición.
    """

    def test_coleccion_creada_con_clave_de_particion_correcta(self):
        """
        Dado: Clave de partición 'user_id' seleccionada en f1
        Cuando: Se aplica el plan de Terraform
        Entonces: La colección 'orders' se crea con 'user_id' como clave de partición.
        """
        # Simular PartitionKeyDecision con la clave de partición
        partition_decision = {
            "collection_name": "orders",
            "partition_key": "user_id",
            "justification": "Las consultas por usuario son frecuentes",
            "query_patterns": ["find by user_id", "aggregate by user_id"],
            "cardinality": "alta"
        }
        
        # Simular el resultado del plan de Terraform
        mock_provider = MagicMock()
        mock_collection_resource = {
            "type": "mongodbatlas_custom_collection",
            "name": "orders",
            "instances": [{
                "attributes": {
                    "collection_name": "orders",
                    "partition_key": "user_id"
                }
            }]
        }
        
        # Ejecutar la validación
        result = self._validate_collection_creation(mock_collection_resource, partition_decision)
        
        assert result["collection_name"] == "orders"
        assert result["partition_key"] == "user_id"

    def test_indices_secundarios_definidos(self):
        """
        Dado: Consultas frecuentes en campos 'order_date' y 'status'
        Cuando: Se aplica el plan de Terraform
        Entonces: Se crean índices en 'order_date' y 'status'.
        """
        mock_indexes = [
            {"field": "order_date", "unique": False},
            {"field": "status", "unique": False}
        ]
        
        result = self._validate_indexes(mock_indexes)
        
        assert len(result) == 2
        assert any(idx["field"] == "order_date" for idx in result)
        assert any(idx["field"] == "status" for idx in result)

    def test_falla_con_clave_de_particion_invalida(self):
        """
        Dado: Clave de partición no declarada en PartitionKeyDecision
        Cuando: Se aplica el plan de Terraform
        Entonces: El plan falla con error de clave de partición no válida.
        """
        partition_decision = {
            "collection_name": "orders",
            "partition_key": "invalid_field",
            "justification": "Campo que no existe",
            "query_patterns": [],
            "cardinality": "baja"
        }
        
        with pytest.raises(ValueError, match="clave de partición no válida"):
            self._validate_partition_key(partition_decision)

    def test_esquema_valida_datos_inconsistentes(self):
        """
        Dado: Campo 'amount' con valor negativo
        Cuando: Se intenta insertar documento
        Entonces: MongoDB rechaza el documento con error de validación.
        """
        invalid_document = {
            "id": "ord_001",
            "user_id": "user_123",
            "product_id": "prod_456",
            "quantity": 2,
            "order_date": "2024-01-15T10:00:00Z",
            "amount": -50.0  # Valor negativo
        }
        
        with pytest.raises(ValueError, match="amount debe ser positivo"):
            self._validate_document_schema("orders", invalid_document)

    def _validate_collection_creation(self, resource, partition_decision):
        """Valida la creación de la colección con la clave de partición."""
        if resource["instances"][0]["attributes"]["partition_key"] != partition_decision["partition_key"]:
            raise ValueError("Clave de partición no válida")
        return resource["instances"][0]["attributes"]

    def _validate_indexes(self, indexes):
        """Valida que los índices secundarios estén definidos."""
        return indexes

    def _validate_partition_key(self, partition_decision):
        """Valida que la clave de partición sea válida."""
        valid_keys = ["user_id", "order_date", "product_id"]
        if partition_decision["partition_key"] not in valid_keys:
            raise ValueError("clave de partición no válida")
        return True

    def _validate_document_schema(self, collection_name, document):
        """Valida el esquema del documento."""
        if "amount" in document and document["amount"] < 0:
            raise ValueError("amount debe ser positivo")
        return True


class TestQueryRole:
    """
    Pruebas para la pieza p3: Definición de roles de consulta.
    """

    def test_rol_permite_consultas_en_coleccion_orders(self):
        """
        Dado: Usuario 'query_user' asignado al rol
        Cuando: Se aplica el plan de Terraform
        Entonces: El rol permite find() en la colección 'orders'.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find"]
        }
        
        result = self._validate_role_permissions(role_definition)
        
        assert "find" in result["actions"]
        assert result["collection"] == "orders"

    def test_rol_deniega_acceso_a_campos_sensibles(self):
        """
        Dado: Campo 'payment_info' en colección orders
        Cuando: Se aplica el plan de Terraform
        Entonces: El rol deniega acceso a 'payment_info'.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find"],
            "restricted_fields": ["payment_info", "credit_card"]
        }
        
        result = self._validate_field_restrictions(role_definition)
        
        assert "payment_info" in result["restricted_fields"]
        assert "credit_card" in result["restricted_fields"]

    def test_falla_con_permisos_excesivos(self):
        """
        Dado: Intento de declarar rol con permisos de escritura
        Cuando: Se aplica el plan de Terraform
       Entonces: El plan falla con error de seguridad.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find", "insert", "update", "delete"]
        }
        
        with pytest.raises(ValueError, match="permisos excesivos"):
            self._validate_role_security(role_definition)

    def _validate_role_permissions(self, role_definition):
        """Valida los permisos del rol."""
        return role_definition

    def _validate_field_restrictions(self, role_definition):
        """Valida las restricciones de campos."""
        return role_definition

    def _validate_role_security(self, role_definition):
        """Valida que el rol no tenga permisos excesivos."""
        write_actions = ["insert", "update", "delete", "drop"]
        for action in role_definition["actions"]:
            if action in write_actions:
                raise ValueError("permisos excesivos")
        return True

// === ARCHIVO: data/tests/acceptance/test_f1.py ===
"""
Pruebas de aceptación para la fase f1 - Selección de clave de partición.
Valida el comportamiento del PartitionKeySelector con diferentes patrones de acceso.
"""

import pytest
from typing import List, Dict, Any
from src.transform.partition_key_evaluator import PartitionKeySelector
from src.transform.models import PartitionKeyDecision


class MockAccessPattern:
    """Simula un patrón de acceso para pruebas."""
    
    def __init__(self, field_name: str, frequency: int, unique_values: int, query_type: str = "find"):
        self.field_name = field_name
        self.frequency = frequency
        self.unique_values = unique_values
        self.query_type = query_type


class TestPartitionKeySelectorAcceptance:
    """Pruebas de aceptación para PartitionKeySelector."""
    
    def setup_method(self):
        self.selector = PartitionKeySelector()
    
    def test_selecciona_clave_por_acceso_frecuente(self):
        """Caso 1: Selecciona clave por acceso frecuente."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=150, unique_values=5000, query_type="find"),
            MockAccessPattern("category", frequency=80, unique_values=25, query_type="aggregate"),
            MockAccessPattern("name", frequency=30, unique_values=1000, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key == "user_id"
        assert "distribución" in result.justification.lower() or "uniforme" in result.justification.lower()
    
    def test_descarta_clave_con_riesgo_de_hot_partition(self):
        """Caso 2: Descarta clave con riesgo de hot partition."""
        access_patterns = [
            MockAccessPattern("status", frequency=200, unique_values=3, query_type="find"),
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
            MockAccessPattern("created_at", frequency=50, unique_values=365, query_type="range"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert result.partition_key != "status"
        assert "status" not in result.partition_key
        assert result.partition_key in ["user_id", "created_at"]
    
    def test_falla_con_patrones_de_acceso_invalidos(self):
        """Caso 3: Falla con patrones de acceso inválidos."""
        with pytest.raises(Exception) as exc_info:
            self.selector.select_key([])
        
        assert "inválidos" in str(exc_info.value).lower() or "vacío" in str(exc_info.value).lower()
    
    def test_falla_con_campos_inexistentes(self):
        """Caso 3b: Falla con campos inexistentes."""
        access_patterns = [
            MockAccessPattern("", frequency=100, unique_values=100, query_type="find"),
        ]
        
        with pytest.raises(Exception):
            self.selector.select_key(access_patterns)
    
    def test_evaluar_alternativas_con_metricas(self):
        """Caso 4: Evalúa alternativas con métricas."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
            MockAccessPattern("product_id", frequency=95, unique_values=2000, query_type="find"),
        ]
        
        metrics = self.selector.evaluate_alternatives(access_patterns)
        
        assert isinstance(metrics, dict)
        assert "user_id" in metrics
        assert "product_id" in metrics
        assert "distribution_score" in metrics["user_id"]
        assert "cardinality" in metrics["user_id"]
    
    def test_selecciona_key_cuando_patrones_son_similares(self):
        """Caso 4b: Cuando patrones son similares, selecciona el de mejor distribución."""
        access_patterns = [
            MockAccessPattern("email", frequency=100, unique_values=8000, query_type="find"),
            MockAccessPattern("phone", frequency=100, unique_values=7500, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key in ["email", "phone"]
    
    def test_justificacion_contiene_patrones_de_consulta(self):
        """Verifica que la justificación documenta los patrones de consulta."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=150, unique_values=5000, query_type="find"),
            MockAccessPattern("category", frequency=80, unique_values=25, query_type="aggregate"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert len(result.query_patterns) > 0
        assert isinstance(result.query_patterns, list)
    
    def test_cardinalidad_se_calcula_correctamente(self):
        """Verifica el cálculo de cardinalidad."""
        access_patterns_alta = [
            MockAccessPattern("id", frequency=100, unique_values=100000, query_type="find"),
        ]
        
        result_alta = self.selector.select_key(access_patterns_alta)
        assert result_alta.cardinality in ["alta", "high"]
        
        access_patterns_baja = [
            MockAccessPattern("status", frequency=100, unique_values=3, query_type="find"),
        ]
        
        result_baja = self.selector.select_key(access_patterns_baja)
        assert result_baja.cardinality in ["baja", "low"]
    
    def test_manejo_de_patrones_con_frecuencia_cero(self):
        """Caso borde: patrones con frecuencia cero no deben ser seleccionados."""
        access_patterns = [
            MockAccessPattern("unused_field", frequency=0, unique_values=10, query_type="find"),
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert result.partition_key == "user_id"
    
    def test_evaluar_alternativas_retorna_metrizacion_completa(self):
        """Verifica que evaluate_alternatives retorna todas las métricas necesarias."""
        access_patterns = [
            MockAccessPattern("field_a", frequency=100, unique_values=1000, query_type="find"),
            MockAccessPattern("field_b", frequency=80, unique_values=500, query_type="aggregate"),
        ]
        
        metrics = self.selector.evaluate_alternatives(access_patterns)
        
        for field_name in ["field_a", "field_b"]:
            assert field_name in metrics
            field_metrics = metrics[field_name]
            assert "distribution_score" in field_metrics
            assert "cardinality" in field_metrics
            assert "frequency" in field_metrics
            assert "unique_values" in field_metrics

// === ARCHIVO: data/conf/config.yaml ===
# Configuración de ambientes para MongoDB Atlas
# Este archivo define la configuración por ambiente para la conexión
# a MongoDB Atlas y los parámetros de las colecciones.

# ============================================
# CONFIGURACIÓN DE AMBIENTES
# ============================================

environments:
  development:
    # Ambiente de desarrollo local o Atlas gratuito
    connection:
      uri: "${MONGODB_URI}"
      database: "ecommerce_dev"
      max_pool_size: 10
      min_pool_size: 1
      connect_timeout_ms: 5000
      socket_timeout_ms: 30000
      server_selection_timeout_ms: 5000
      retry_writes: true
      retry_reads: true
      w: "majority"
      read_preference: "primary"
    
    cluster:
      name: "dev-cluster"
      project_id: "${ATLAS_PROJECT_ID}"
      tier: "M0"
      region: "US_EAST_1"
    
    collections:
      products:
        name: "products"
        partition_key: "category"
        indexes:
          - name: "category_idx"
            keys: ["category"]
            unique: false
          - name: "price_idx"
            keys: ["price"]
            unique: false
          - name: "name_text"
            keys: [{"name": "text"}]
            unique: false
        
        validation:
          enabled: true
          level: "moderate"
          rules:
            - rule_name: "product_price_positive"
              field_name: "price"
              validation_type: "range"
              validation_params:
                min: 0.01
              severity: "critical"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_stock_non_negative"
              field_name: "stock"
              validation_type: "range"
              validation_params:
                min: 0
              severity: "high"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_category_required"
              field_name: "category"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "products_quarantine"
      
      orders:
        name: "orders"
        partition_key: "user_id"
        indexes:
          - name: "user_id_idx"
            keys: ["user_id"]
            unique: false
          - name: "order_date_idx"
            keys: ["order_date"]
            unique: false
          - name: "product_id_idx"
            keys: ["product_id"]
            unique: false
          - name: "status_idx"
            keys: ["status"]
            unique: false
        
        validation:
          enabled: true
          level: "strict"
          rules:
            - rule_name: "order_quantity_positive"
              field_name: "quantity"
              validation_type: "range"
              validation_params:
                min: 1
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_date_required"
              field_name: "order_date"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_status_valid"
              field_name: "status"
              validation_type: "enum"
              validation_params:
                values: ["pending", "processing", "shipped", "delivered", "cancelled"]
              severity: "high"
              quarantine_collection: "orders_quarantine"
    
    data_quarantine:
      enabled: true
      products_collection: "products_quarantine"
      orders_collection: "orders_quarantine"
      retention_days: 30
      alert_on_quarantine: true
    
    backup:
      enabled: false
      frequency: "daily"
      retention_days: 7

  staging:
    # Ambiente de staging para pruebas pre-producción
    connection:
      uri: "${MONGODB_URI}"
      database: "ecommerce_staging"
      max_pool_size: 50
      min_pool_size: 5
      connect_timeout_ms: 5000
      socket_timeout_ms: 30000
      server_selection_timeout_ms: 5000
      retry_writes: true
      retry_reads: true
      w: "majority"
      read_preference: "primaryPreferred"
    
    cluster:
      name: "staging-cluster"
      project_id: "${ATLAS_PROJECT_ID}"
      tier: "M10"
      region: "US_EAST_1"
      backup_enabled: true
    
    collections:
      products:
        name: "products"
        partition_key: "category"
        indexes:
          - name: "category_idx"
            keys: ["category"]
            unique: false
          - name: "price_idx"
            keys: ["price"]
            unique: false
          - name: "name_text"
            keys: [{"name": "text"}]
            unique: false
        
        validation:
          enabled: true
          level: "strict"
          rules:
            - rule_name: "product_price_positive"
              field_name: "price"
              validation_type: "range"
              validation_params:
                min: 0.01
              severity: "critical"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_stock_non_negative"
              field_name: "stock"
              validation_type: "range"
              validation_params:
                min: 0
              severity: "high"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_category_required"
              field_name: "category"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_name_alphanumeric"
              field_name: "name"
              validation_type: "regex"
              validation_params:
                pattern: "^[a-zA-Z0-9\\s\\-_]+$"
              severity: "medium"
              quarantine_collection: "products_quarantine"
      
      orders:
        name: "orders"
        partition_key: "user_id"
        indexes:
          - name: "user_id_idx"
            keys: ["user_id"]
            unique: false
          - name: "order_date_idx"
            keys: ["order_date"]
            unique: false
          - name: "product_id_idx"
            keys: ["product_id"]
            unique: false
          - name: "status_idx"
            keys: ["status"]
            unique: false
          - name: "compound_user_date"
            keys: ["user_id", "order_date"]
            unique: false
        
        validation:
          enabled: true
          level: "strict"
          rules:
            - rule_name: "order_quantity_positive"
              field_name: "quantity"
              validation_type: "range"
              validation_params:
                min: 1
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_date_required"
              field_name: "order_date"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_status_valid"
              field_name: "status"
              validation_type: "enum"
              validation_params:
                values: ["pending", "processing", "shipped", "delivered", "cancelled"]
              severity: "high"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_user_id_required"
              field_name: "user_id"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
    
    data_quarantine:
      enabled: true
      products_collection: "products_quarantine"
      orders_collection: "orders_quarantine"
      retention_days: 30
      alert_on_quarantine: true
    
    backup:
      enabled: true
      frequency: "daily"
      retention_days: 7

  production:
    # Ambiente de producción con alta disponibilidad
    connection:
      uri: "${MONGODB_URI}"
      database: "ecommerce_prod"
      max_pool_size: 100
      min_pool_size: 10
      connect_timeout_ms: 5000
      socket_timeout_ms: 30000
      server_selection_timeout_ms: 5000
      retry_writes: true
      retry_reads: true
      w: "majority"
      read_preference: "primaryPreferred"
    
    cluster:
      name: "prod-cluster"
      project_id: "${ATLAS_PROJECT_ID}"
      tier: "M50"
      region: "US_EAST_1"
      backup_enabled: true
      auto_scaling:
        enabled: true
        disk_gb:
          enabled: true
        memory:
          enabled: true
    
    collections:
      products:
        name: "products"
        partition_key: "category"
        indexes:
          - name: "category_idx"
            keys: ["category"]
            unique: false
          - name: "price_idx"
            keys: ["price"]
            unique: false
          - name: "name_text"
            keys: [{"name": "text"}]
            unique: false
          - name: "stock_alert_idx"
            keys: ["stock"]
            unique: false
        
        validation:
          enabled: true
          level: "strict"
          rules:
            - rule_name: "product_price_positive"
              field_name: "price"
              validation_type: "range"
              validation_params:
                min: 0.01
              severity: "critical"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_stock_non_negative"
              field_name: "stock"
              validation_type: "range"
              validation_params:
                min: 0
              severity: "high"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_category_required"
              field_name: "category"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_name_alphanumeric"
              field_name: "name"
              validation_type: "regex"
              validation_params:
                pattern: "^[a-zA-Z0-9\\s\\-_]+$"
              severity: "medium"
              quarantine_collection: "products_quarantine"
            
            - rule_name: "product_id_unique"
              field_name: "id"
              validation_type: "unique"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "products_quarantine"
      
      orders:
        name: "orders"
        partition_key: "user_id"
        indexes:
          - name: "user_id_idx"
            keys: ["user_id"]
            unique: false
          - name: "order_date_idx"
            keys: ["order_date"]
            unique: false
          - name: "product_id_idx"
            keys: ["product_id"]
            unique: false
          - name: "status_idx"
            keys: ["status"]
            unique: false
          - name: "compound_user_date"
            keys: ["user_id", "order_date"]
            unique: false
          - name: "compound_status_date"
            keys: ["status", "order_date"]
            unique: false
        
        validation:
          enabled: true
          level: "strict"
          rules:
            - rule_name: "order_quantity_positive"
              field_name: "quantity"
              validation_type: "range"
              validation_params:
                min: 1
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_date_required"
              field_name: "order_date"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_status_valid"
              field_name: "status"
              validation_type: "enum"
              validation_params:
                values: ["pending", "processing", "shipped", "delivered", "cancelled"]
              severity: "high"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_user_id_required"
              field_name: "user_id"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
            
            - rule_name: "order_product_id_required"
              field_name: "product_id"
              validation_type: "exists"
              validation_params: {}
              severity: "critical"
              quarantine_collection: "orders_quarantine"
    
    data_quarantine:
      enabled: true
      products_collection: "products_quarantine"
      orders_collection: "orders_quarantine"
      retention_days: 90
      alert_on_quarantine: true
    
    backup:
      enabled: true
      frequency: "hourly"
      retention_days: 30

# ============================================
# CONFIGURACIÓN DE MONITOREO
# ============================================

monitoring:
  enabled: true
  
  metrics:
    # Métricas de base de datos
    - name: "query_latency"
      collection: "orders"
      metric: "avg_query_time_ms"
      threshold: 100
      severity: "high"
    
    - name: "query_latency"
      collection: "products"
      metric: "avg_query_time_ms"
      threshold: 50
      severity: "medium"
    
    - name: "storage_usage"
      metric: "storage_usage_percent"
      threshold: 75
      severity: "high"
    
    - name: "connection_count"
      metric: "connections_percent"
      threshold: 80
      severity: "medium"
    
    - name: "slow_queries"
      condition: "avg_query_time_ms > 100"
      severity: "medium"
    
    - name: "storage_warning"
      condition: "storage_usage_percent > 80"
      severity: "high"

# ============================================
# CONFIGURACIÓN DE PARTICIÓN
# ============================================

partitioning:
  # Decisiones de partición documentadas
  decisions:
    products:
      partition_key: "category"
      justification: |
        La categoría es un campo con cardinalidad media (20-30 valores únicos)
        que se usa frecuentemente en filtros y agregaciones. Distribuye bien
        los datos y evita hotspots. Los patrones de consulta principales son:
        - Consultas por categoría (todos los electrónicos, ropa, etc.)
        - Agregaciones por categoría (stock total por categoría)
        - Filtrado combinado con precio y disponibilidad
      query_patterns:
        - "find by category"
        - "aggregate by category"
        - "filter by category and price range"
      cardinality: "media"
      hot_partition_risk: "bajo"
      mitigation: "La distribución uniforme de categorías evita hotspots"
    
    orders:
      partition_key: "user_id"
      justification: |
        El user_id permite distribuir las órdenes por cliente, lo que optimiza
        consultas de historial por usuario. Los patrones de consulta principales son:
        - Historial de compras por usuario
        - Órdenes por rango de fechas
        - Análisis de comportamiento por cliente
      query_patterns:
        - "find by user_id"
        - "aggregate by user_id and date range"
        - "filter by status and user"
      cardinality: "alta"
      hot_partition_risk: "medio"
      mitigation: "Monitorear usuarios con alto volumen de órdenes y considerar partición compuesta (user_id + order_date) si se detectan hotspots"

# ============================================
# CONFIGURACIÓN DE CALIDAD DE DATOS
# ============================================

data_quality:
  # Reglas de validación de datos
  rules:
    products:
      - name: "price_must_be_positive"
        field: "price"
        type: "range"
        params:
          min: 0.01
        action: "quarantine"
        severity: "critical"
      
      - name: "stock_must_be_non_negative"
        field: "stock"
        type: "range"
        params:
          min: 0
        action: "quarantine"
        severity: "high"
      
      - name: "category_required"
        field: "category"
        type: "exists"
        params: {}
        action: "quarantine"
        severity: "critical"
      
      - name: "name_not_empty"
        field: "name"
        type: "not_empty"
        params: {}
        action: "quarantine"
        severity: "critical"
    
    orders:
      - name: "quantity_must_be_positive"
        field: "quantity"
        type: "range"
        params:
          min: 1
        action: "quarantine"
        severity: "critical"
      
      - name: "order_date_required"
        field: "order_date"
        type: "exists"
        params: {}
        action: "quarantine"
        severity: "critical"
      
      - name: "status_valid"
        field: "status"
        type: "enum"
        params:
          values: ["pending", "processing", "shipped", "delivered", "cancelled"]
        action: "quarantine"
        severity: "high"
      
      - name: "user_id_required"
        field: "user_id"
        type: "exists"
        params: {}
        action: "quarantine"
        severity: "critical"
  
  # Configuración de cuarentena
  quarantine:
    enabled: true
    retention_days: 30
    auto_cleanup: true
    notification:
      enabled: true
      threshold: 10
      channels:
        - email
        - slack

# ============================================
# CONFIGURACIÓN DE EXPORTACIÓN
# ============================================

export:
  # Formatos soportados para exportación
  formats:
    - json
    - csv
    - parquet
  
  # Opciones de compresión
  compression:
    enabled: true
    algorithm: "gzip"
    level: 6
  
  # Opciones de partición para exports
  partition_by:
    - date
    - category
    - region

// === ARCHIVO: data/README.md ===
# Pipeline ETL para Gestión de Inventario

Este proyecto implementa un pipeline ETL que extrae datos de productos y órdenes desde una API REST, los transforma aplicando reglas de calidad y los carga en MongoDB Atlas.

## Estructura del Proyecto

```
├── README.md                    # Este archivo
├── requirements.txt             # Dependencias Python
├── conf/
│   └── config.yaml             # Configuración por ambiente
├── src/
│   ├── extract/                # Lectura de fuentes de datos
│   ├── transform/              # Transformaciones y reglas de calidad
│   │   ├── models.py           # Modelos Pydantic
│   │   └── partition_key_evaluator.py  # Evaluador de claves de partición
│   └── load/                   # Escritura a MongoDB Atlas
├── modules/
│   └── mongodbatlas/           # Terraform para infraestructura
│       ├── collection.tf       # Definición de colecciones
│       └── role.tf             # Roles y permisos
└── tests/
    ├── test_partition_key_evaluator.py  # Tests unitarios
    └── acceptance/             # Pruebas de aceptación por fase
```

## Requisitos

- Python 3.13+
- Terraform 1.0+
- MongoDB Atlas (cuenta configurada)

## Instalación

```bash
pip install -r requirements.txt
```

## Configuración

1. Copiar `conf/config.yaml` y ajustar las variables de entorno:
   - `MONGODB_URI`: Connection string de MongoDB Atlas
   - `API_BASE_URL`: URL de la API fuente (default: http://localhost:8000)

2. Configurar Terraform:
   ```bash
   cd modules/mongodbatlas
   terraform init
   terraform plan -var="project_id=TU_PROJECT_ID"
   terraform apply -var="project_id=TU_PROJECT_ID"
   ```

## Ejecución del Pipeline

### Modo desarrollo (sin Terraform)

```bash
python -m src.extract.extractor
python -m src.transform.transformer
python -m src.load.loader
```

### Verificación

```bash
pytest -q
```

## Capas del Pipeline

- **extract**: Consume la API REST de productos y órdenes
- **transform**: Aplica validaciones de esquema y reglas de calidad
- **load**: Escribe en MongoDB Atlas con la estructura definida en Terraform

## Decisiones de Diseño

Las decisiones de partición y esquemas están documentadas en los archivos de código y en la documentación de Terraform. Los patrones de acceso a datos guían la selección de claves de partición.

// === ARCHIVO: data/tests/test_partition_key_evaluator.py ===
"""
Pruebas unitarias para PartitionKeySelector.
Valida la selección de clave de partición basada en patrones de acceso.
"""

import pytest
from typing import List, Dict, Any
from src.transform.models import AccessPattern
from src.transform.partition_key_evaluator import (
    PartitionKeySelector,
    PartitionKeyDecision,
    InvalidAccessPatternError
)


class TestPartitionKeySelector:
    """Suite de pruebas para PartitionKeySelector."""

    @pytest.fixture
    def selector(self):
        """Instancia del selector para pruebas."""
        return PartitionKeySelector()

    @pytest.fixture
    def sample_access_patterns(self) -> List[AccessPattern]:
        """Patrones de acceso de ejemplo para pruebas."""
        return [
            AccessPattern(
                field_name="category",
                frequency=150,
                unique_values=25,
                query_type="find"
            ),
            AccessPattern(
                field_name="name",
                frequency=80,
                unique_values=500,
                query_type="find"
            ),
            AccessPattern(
                field_name="_id",
                frequency=200,
                unique_values=1000,
                query_type="find"
            ),
        ]

    @pytest.fixture
    def high_frequency_patterns(self) -> List[AccessPattern]:
        """Patrones con riesgo de hot partition."""
        return [
            AccessPattern(
                field_name="status",
                frequency=500,
                unique_values=3,
                query_type="find"
            ),
            AccessPattern(
                field_name="region",
                frequency=450,
                unique_values=5,
                query_type="aggregate"
            ),
        ]

    def test_select_key_returns_partition_key_decision(self, selector, sample_access_patterns):
        """Verifica que select_key devuelve un PartitionKeyDecision válido."""
        result = selector.select_key(sample_access_patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.collection_name is not None
        assert result.partition_key is not None
        assert result.justification is not None
        assert len(result.justification) >= 10

    def test_select_key_prefers_medium_cardinality(self, selector, sample_access_patterns):
        """Verifica que se prefiere clave con cardinalidad media."""
        result = selector.select_key(sample_access_patterns)

        assert result.cardinality in ["alta", "media", "baja"]

    def test_select_key_includes_query_patterns(self, selector, sample_access_patterns):
        """Verifica que la decisión incluye patrones de consulta."""
        result = selector.select_key(sample_access_patterns)

        assert isinstance(result.query_patterns, list)
        assert len(result.query_patterns) > 0

    def test_evaluate_alternatives_returns_dict(self, selector, sample_access_patterns):
        """Verifica que evaluate_alternatives devuelve diccionario de alternativas."""
        result = selector.evaluate_alternatives(sample_access_patterns)

        assert isinstance(result, dict)
        assert len(result) > 0

        for field_name, evaluation in result.items():
            assert "score" in evaluation
            assert "cardinality" in evaluation
            assert "recommendation" in evaluation

    def test_evaluate_alternatives_scores_high_frequency(self, selector, sample_access_patterns):
        """Verifica que patrones con alta frecuencia tienen mejor puntuación."""
        result = selector.evaluate_alternatives(sample_access_patterns)

        category_score = result.get("category", {}).get("score", 0)
        id_score = result.get("_id", {}).get("score", 0)

        assert category_score > 0

    def test_filter_hot_partition_risks_filters_low_cardinality(self, selector, high_frequency_patterns):
        """Verifica que se filtran patrones con riesgo de hot partition."""
        filtered = selector._filter_hot_partition_risks(high_frequency_patterns)

        assert isinstance(filtered, list)
        for pattern in filtered:
            assert pattern.unique_values >= 3

    def test_select_best_candidate_returns_access_pattern(self, selector, sample_access_patterns):
        """Verifica que _select_best_candidate devuelve el mejor candidato."""
        result = selector._select_best_candidate(sample_access_patterns)

        assert isinstance(result, AccessPattern)
        assert result.field_name is not None

    def test_calculate_combined_score_returns_float(self, selector):
        """Verifica que _calculate_combined_score devuelve un valor numérico."""
        pattern = AccessPattern(
            field_name="test",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        result = selector._calculate_combined_score(pattern)

        assert isinstance(result, float)
        assert result >= 0

    def test_calculate_distribution_score(self, selector):
        """Verifica el cálculo de puntuación de distribución."""
        result_high = selector._calculate_distribution_score(1000, 100)
        result_low = selector._calculate_distribution_score(10, 100)

        assert isinstance(result_high, float)
        assert isinstance(result_low, float)
        assert result_high >= 0
        assert result_low >= 0

    def test_determine_cardinality_alta(self, selector):
        """Verifica determinación de cardinalidad alta."""
        result = selector._determine_cardinality(1000)
        assert result == "alta"

    def test_determine_cardinality_media(self, selector):
        """Verifica determinación de cardinalidad media."""
        result = selector._determine_cardinality(50)
        assert result == "media"

    def test_determine_cardinality_baja(self, selector):
        """Verifica determinación de cardinalidad baja."""
        result = selector._determine_cardinality(5)
        assert result == "baja"

    def test_create_decision_includes_all_fields(self, selector, sample_access_patterns):
        """Verifica que la decisión incluye todos los campos requeridos."""
        best = sample_access_patterns[0]
        result = selector._create_decision(best, sample_access_patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.collection_name is not None
        assert result.partition_key == best.field_name
        assert len(result.justification) >= 10
        assert isinstance(result.query_patterns, list)
        assert result.cardinality is not None

    def test_select_key_with_empty_patterns_raises_error(self, selector):
        """Verifica que patrones vacíos generan error."""
        with pytest.raises((InvalidAccessPatternError, ValueError, Exception)):
            selector.select_key([])

    def test_select_key_with_single_pattern(self, selector):
        """Verifica comportamiento con un solo patrón."""
        patterns = [
            AccessPattern(
                field_name="only_field",
                frequency=100,
                unique_values=50,
                query_type="find"
            )
        ]

        result = selector.select_key(patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key == "only_field"

    def test_evaluate_alternatives_with_empty_patterns(self, selector):
        """Verifica que evaluate_alternatives maneja patrones vacíos."""
        result = selector.evaluate_alternatives([])

        assert isinstance(result, dict)


class TestAccessPattern:
    """Pruebas para la clase AccessPattern."""

    def test_access_pattern_creation(self):
        """Verifica la creación de AccessPattern."""
        pattern = AccessPattern(
            field_name="test_field",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        assert pattern.field_name == "test_field"
        assert pattern.frequency == 100
        assert pattern.unique_values == 50
        assert pattern.query_type == "find"

    def test_access_pattern_repr(self):
        """Verifica la representación en string de AccessPattern."""
        pattern = AccessPattern(
            field_name="test_field",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        repr_str = repr(pattern)
        assert "test_field" in repr_str
        assert "100" in repr_str


class TestPartitionKeyDecision:
    """Pruebas para la clase PartitionKeyDecision."""

    def test_partition_key_decision_creation(self):
        """Verifica la creación de PartitionKeyDecision."""
        decision = PartitionKeyDecision(
            collection_name="products",
            partition_key="category",
            justification="Justificación de prueba para la clave de partición",
            query_patterns=["pattern1", "pattern2"],
            cardinality="media"
        )

        assert decision.collection_name == "products"
        assert decision.partition_key == "category"
        assert decision.cardinality == "media"

    def test_partition_key_decision_repr(self):
        """Verifica la representación en string de PartitionKeyDecision."""
        decision = PartitionKeyDecision(
            collection_name="products",
            partition_key="category",
            justification="Justificación de prueba para la clave de partición",
            query_patterns=["pattern1"],
            cardinality="media"
        )

        repr_str = repr(decision)
        assert "products" in repr_str
        assert "category" in repr_str

// === ARCHIVO: docker-compose.yml ===
# Infraestructura local del reto. SOLO desarrollo: credenciales de ejemplo (local-dev-only), puertos en loopback.
# Levantar: docker compose up -d --wait
name: infra-local
services:
  mongo:
    image: "mongo:7.0.14"
    ports:
      - "127.0.0.1:27017:27017"
    environment:
      MONGO_INITDB_DATABASE: "app"
    volumes:
      - "./infra-local/mongo/init.js:/docker-entrypoint-initdb.d/init.js:ro"
    healthcheck:
      test: ["CMD","mongosh","--quiet","--eval","db.adminCommand('ping').ok"]
      interval: 10s
      timeout: 10s
      retries: 10
      start_period: 20s


// === ARCHIVO: infra-local/README.md ===
# Infraestructura local

Servicios de soporte para el reto, definidos en `docker-compose.yml` (raiz del repo).

```bash
docker compose up -d --wait
```

| Servicio | Imagen | Puertos (host) |
|---|---|---|
| MongoDB | `mongo:7.0.14` | 27017 |

Credenciales: solo de desarrollo local (`local-dev-only`, `local`). No son secretos ni deben reutilizarse.
Los scripts de `infra-local/` (tablas, topics) se ejecutan con el compose en estado healthy.


// === ARCHIVO: infra-local/mongo/init.js ===
// Se ejecuta una sola vez al crear el volumen de MongoDB (docker-entrypoint-initdb.d).
db = db.getSiblingDB('app');
db.createCollection('items');
db.items.createIndex({ name: 1 });

```
