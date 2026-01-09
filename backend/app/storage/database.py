from motor.motor_asyncio import AsyncIOMotorClient
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MONGODB_URL: str
    DATABASE_NAME: str = "signal_network"
    
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()

class MongoManager:
    def __init__(self):
        self.client = AsyncIOMotorClient(settings.MONGODB_URL)
        self.db = self.client[settings.DATABASE_NAME]

    def get_collection(self, name: str):
        return self.db[name]

# Global instance
db_manager = MongoManager()