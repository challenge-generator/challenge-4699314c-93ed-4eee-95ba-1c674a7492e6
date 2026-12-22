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