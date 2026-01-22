"""
MongoDB Connection Manager with Singleton Pattern
Manages database lifecycle and connection pooling.
"""
from motor.motor_asyncio import AsyncIOMotorClient
from ..config import settings
import logging

logger = logging.getLogger(__name__)

class MongoDB:
    """
    Singleton pattern for MongoDB connection management.
    Ensures a single connection pool across the application.
    """
    
    client: AsyncIOMotorClient = None
    
    @classmethod
    async def connect(cls):
        """Initialize MongoDB connection with production-grade settings."""
        if cls.client is None:
            logger.info("Connecting to MongoDB Cluster...")
            cls.client = AsyncIOMotorClient(
                settings.MONGODB_URL,
                # Production Tuning
                maxPoolSize=10,
                minPoolSize=1,
                serverSelectionTimeoutMS=5000
            )
            
            # Verify connection
            await cls.client.admin.command('ping')
            logger.info("✅ MongoDB connection established")
    
    @classmethod
    async def close(cls):
        """Close MongoDB connection gracefully."""
        if cls.client:
            cls.client.close()
            cls.client = None
            logger.info("MongoDB connection closed")
    
    @classmethod
    def get_database(cls):
        """Get the database instance."""
        if cls.client is None:
            raise RuntimeError("MongoDB not connected. Call MongoDB.connect() first.")
        return cls.client[settings.DATABASE_NAME]

# Singleton instance
db = MongoDB()
