"""
SIGNAL System - Quick Start Script
Launches the FastAPI application with optimized settings.
"""
import uvicorn
import sys
from pathlib import Path

# Add the parent directory to the path to ensure imports work
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    print("🚀 Starting SIGNAL System...")
    print("📡 API Documentation: http://127.0.0.1:8000/docs")
    print("📊 Health Check: http://127.0.0.1:8000/health/")
    print("🔄 Auto-reload enabled for development")
    print("\nPress CTRL+C to stop the server\n")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
