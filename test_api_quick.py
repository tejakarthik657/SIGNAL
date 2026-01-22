"""
Quick API Test - Verify SIGNAL Gateway is working
Run this in a separate terminal while the server is running.
"""
import httpx
import asyncio
import json

BASE_URL = "http://localhost:8000"

async def test_api():
    async with httpx.AsyncClient() as client:
        print("🧪 Testing SIGNAL API...\n")
        
        # Test 1: Root endpoint
        print("1️⃣ Testing root endpoint...")
        response = await client.get(f"{BASE_URL}/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        
        # Test 2: Health check
        print("2️⃣ Testing health check...")
        response = await client.get(f"{BASE_URL}/health/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        
        # Test 3: Database health
        print("3️⃣ Testing database health...")
        response = await client.get(f"{BASE_URL}/health/database")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}\n")
        
        # Test 4: Ingest a signal
        print("4️⃣ Testing signal ingestion...")
        signal_data = {
            "content": "Emergency: Fire reported at Main Street building",
            "source_id": "test_emergency_001",
            "location": {"lat": 40.7, "lng": -74.0}
        }
        response = await client.post(f"{BASE_URL}/signals/", json=signal_data)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Signal ID: {data['id']}")
            print(f"   Priority: {data['priority']}")
            print(f"   Category: {data['category']}")
            print(f"   Confidence: {data['confidence']}\n")
        else:
            print(f"   Error: {response.text}\n")
        
        # Test 5: Get signal feed
        print("5️⃣ Testing signal feed...")
        response = await client.get(f"{BASE_URL}/signals/feed")
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            signals = response.json()
            print(f"   Found {len(signals)} signals")
            if signals:
                print(f"   Latest signal: {signals[0]['content'][:50]}...\n")
        else:
            print(f"   Error: {response.text}\n")
        
        print("✅ All API tests completed!")

if __name__ == "__main__":
    try:
        asyncio.run(test_api())
    except httpx.ConnectError:
        print("❌ Error: Could not connect to the server.")
        print("   Make sure the server is running: python start_server.py")
    except Exception as e:
        print(f"❌ Error: {e}")
