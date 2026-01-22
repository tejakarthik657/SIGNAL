"""
Week 3 Test: Gateway API Validation
Tests FastAPI endpoints, async processing, and Pydantic validation.
"""
import pytest
from httpx import AsyncClient
from app.main import app
from app.storage.mongodb import db


@pytest.fixture(scope="module")
async def setup_teardown():
    """Initialize and cleanup database for testing."""
    await db.connect()
    yield
    await db.close()


@pytest.mark.asyncio
async def test_root_endpoint(setup_teardown):
    """Test the root endpoint returns system status."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
    
    assert response.status_code == 200
    assert response.json()["message"] == "SIGNAL System Online"
    assert response.json()["docs"] == "/docs"


@pytest.mark.asyncio
async def test_health_check(setup_teardown):
    """Test basic health check endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health/")
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "online"
    assert data["service"] == "SIGNAL System"


@pytest.mark.asyncio
async def test_database_health(setup_teardown):
    """Test database connection health check."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health/database")
    
    assert response.status_code == 200
    data = response.json()
    assert data["database"] == "MongoDB"
    # Note: Status may be "connected" or "disconnected" depending on environment


@pytest.mark.asyncio
async def test_ingest_signal_valid(setup_teardown):
    """Test ingesting a valid signal."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        payload = {
            "content": "Emergency: Fire reported at Building 5",
            "source_id": "test_sensor_001",
            "location": {"lat": 40.7, "lng": -74.0}
        }
        response = await client.post("/signals/", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["content"] == payload["content"]
    assert "priority" in data
    assert "category" in data
    assert "confidence" in data
    assert "processing_trace" in data


@pytest.mark.asyncio
async def test_ingest_signal_invalid_empty_content(setup_teardown):
    """Test that empty content is rejected."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        payload = {
            "content": "",  # Invalid: empty string
            "source_id": "test_sensor_002"
        }
        response = await client.post("/signals/", json=payload)
    
    assert response.status_code == 422  # Validation error


@pytest.mark.asyncio
async def test_ingest_signal_invalid_long_content(setup_teardown):
    """Test that content exceeding max length is rejected."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        payload = {
            "content": "x" * 1001,  # Invalid: exceeds 1000 char limit
            "source_id": "test_sensor_003"
        }
        response = await client.post("/signals/", json=payload)
    
    assert response.status_code == 422  # Validation error


@pytest.mark.asyncio
async def test_ingest_signal_missing_required_field(setup_teardown):
    """Test that missing required fields are rejected."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        payload = {
            "content": "Test signal"
            # Missing: source_id
        }
        response = await client.post("/signals/", json=payload)
    
    assert response.status_code == 422  # Validation error


@pytest.mark.asyncio
async def test_get_signal_feed(setup_teardown):
    """Test retrieving signal feed."""
    # First, ingest a test signal
    async with AsyncClient(app=app, base_url="http://test") as client:
        payload = {
            "content": "Community event: Park cleanup scheduled",
            "source_id": "test_community_001"
        }
        await client.post("/signals/", json=payload)
        
        # Now retrieve the feed
        response = await client.get("/signals/feed")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_get_signal_feed_with_priority_filter(setup_teardown):
    """Test retrieving signal feed with priority filtering."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Ingest high-priority signal
        payload = {
            "content": "URGENT: Major accident on Highway 101",
            "source_id": "test_emergency_001"
        }
        await client.post("/signals/", json=payload)
        
        # Retrieve high-priority signals only
        response = await client.get("/signals/feed?priority_min=3")
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    # Verify all returned signals have priority >= 3
    for signal in data:
        assert signal["priority"] >= 3


@pytest.mark.asyncio
async def test_system_diagnostics(setup_teardown):
    """Test system diagnostics endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health/system")
    
    assert response.status_code == 200
    data = response.json()
    # Note: Status may vary, but the response should have expected fields
    assert "status" in data


@pytest.mark.asyncio
async def test_priority_rule_activation(setup_teardown):
    """Test that priority rules are correctly applied to signals."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        # Test emergency keyword triggers high priority
        emergency_payload = {
            "content": "EMERGENCY: Gas leak detected in residential area",
            "source_id": "test_sensor_emergency"
        }
        response = await client.post("/signals/", json=emergency_payload)
        
        assert response.status_code == 200
        data = response.json()
        # Emergency signals should have high priority
        assert data["priority"] >= 3  # At least HIGH priority
        
        # Test normal signal gets lower priority
        normal_payload = {
            "content": "Weather update: Sunny conditions expected",
            "source_id": "test_sensor_weather"
        }
        response = await client.post("/signals/", json=normal_payload)
        
        assert response.status_code == 200
        data = response.json()
        # Normal signals should have lower priority
        assert data["priority"] <= 2  # At most MEDIUM priority


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--asyncio-mode=auto"])
