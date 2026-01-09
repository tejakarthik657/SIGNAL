import asyncio
import httpx
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic_settings import BaseSettings
import sys

class Settings(BaseSettings):
    PROJECT_NAME: str = "SIGNAL"
    MONGODB_URL: str
    DATABASE_NAME: str = "signal_network"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "mistral-nemo"
    
    class Config:
        env_file = ".env"

try:
    settings = Settings()
except Exception as e:
    print(f"❌ Error loading .env file: {e}")
    sys.exit(1)

async def check_systems():
    print("🚀 Starting SIGNAL Smoke Test (Cluster Mode)...")
    
    # 1. Test MongoDB Cluster
    try:
        # We set a short timeout so we don't hang forever if the IP isn't whitelisted
        client = AsyncIOMotorClient(settings.MONGODB_URL, serverSelectionTimeoutMS=5000)
        await client.admin.command('ping')
        print("✅ MongoDB Cluster: Connected Successfully")
    except Exception as e:
        print(f"❌ MongoDB Cluster: Failed. Check your connection string and IP Whitelist. Error: {e}")

    # 2. Test Ollama (Local Docker/Service)
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{settings.OLLAMA_BASE_URL}/api/generate",
                json={"model": settings.LLM_MODEL, "prompt": "hi", "stream": False},
                timeout=10.0
            )
            if response.status_code == 200:
                print(f"✅ Ollama: Found {settings.LLM_MODEL} and responding.")
            else:
                print(f"❌ Ollama: Found, but error code {response.status_code}")
                print(f"   Response: {response.text}")
        except Exception as e:
            print(f"❌ Ollama: Not found. Ensure Ollama is running locally. ({e})")

if __name__ == "__main__":
    asyncio.run(check_systems())