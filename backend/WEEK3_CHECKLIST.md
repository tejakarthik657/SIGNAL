# 📋 Week 3 Checklist - Complete Verification Guide

## Quick Verification

**Run the automated checklist:**
```bash
cd C:\Projects\pop\signal_network\backend

# Terminal 1: Start the server
python start_server.py

# Terminal 2: Run verification
python verify_week3_checklist.py
```

---

## ✅ ITEM 1: Server Starts Without Errors

**Command:**
```bash
cd C:\Projects\pop\signal_network\backend
python start_server.py
```

**Expected Output:**
```
🚀 Starting SIGNAL System...
📡 API Documentation: http://127.0.0.1:8000/docs
📊 Health Check: http://127.0.0.1:8000/health/
🔄 Auto-reload enabled for development

INFO: Uvicorn running on http://0.0.0.0:8000
INFO: Started server process [xxxxx]
INFO: Waiting for application startup.
INFO: MongoDB connection established
INFO: Application startup complete.
```

**✓ Success Criteria:**
- No `ModuleNotFoundError` or import errors
- MongoDB connects successfully
- Server listens on port 8000
- Auto-reload is active

---

## ✅ ITEM 2: POST /signals/ Returns 200 OK with processing_trace

### Method 1: PowerShell
```powershell
$body = @{
    content = "Emergency: Fire reported at Main Street"
    source_id = "test_001"
    location = @{lat = 40.7; lng = -74.0}
} | ConvertTo-Json

Invoke-RestMethod -Method POST `
  -Uri http://localhost:8000/signals/ `
  -Body $body `
  -ContentType "application/json"
```

### Method 2: PyCharm HTTP Client
Open `test_api.http` and click the green play button next to:
```http
POST http://localhost:8000/signals/
Content-Type: application/json

{
  "content": "Emergency: Chemical spill on Sector 7",
  "source_id": "sensor_99",
  "location": {"lat": 40.7, "lng": -74.0}
}
```

### Method 3: Swagger UI
1. Open: http://127.0.0.1:8000/docs
2. Expand `POST /signals/`
3. Click "Try it out"
4. Fill in the request body
5. Click "Execute"

**Expected Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2026-01-22T10:30:00",
  "content": "Emergency: Fire reported at Main Street",
  "priority": 5,
  "category": "emergency",
  "confidence": 0.85,
  "processing_trace": [
    {
      "rule": "EmergencyKeywordRule",
      "duration_ms": 2.5,
      "changes": {
        "priority": "CRITICAL",
        "category": "emergency"
      }
    },
    {
      "rule": "ConfidenceBoostRule",
      "duration_ms": 1.2,
      "changes": {
        "confidence": 0.85
      }
    }
  ]
}
```

**✓ Success Criteria:**
- HTTP Status: `200 OK`
- Response contains `id`, `timestamp`, `content`, `priority`, `category`, `confidence`
- `processing_trace` array exists with at least one rule execution
- Each trace entry has `rule`, `duration_ms`, and `changes`

---

## ✅ ITEM 3: View Signals in MongoDB via PyCharm

### Setup PyCharm Database Connection

1. **Open Database Tool Window**
   - `View` → `Tool Windows` → `Database`
   - Or press `Alt+1` → Select "Database" tab

2. **Add MongoDB Data Source**
   - Click `+` (New)
   - Select `Data Source` → `MongoDB`

3. **Configure Connection**
   ```
   Name: SIGNAL MongoDB
   Connection String: mongodb://localhost:27017/
   Authentication Database: admin
   ```

4. **Test & Apply**
   - Click `Test Connection`
   - Should show: "Successful"
   - Click `Apply` → `OK`

5. **Navigate to Collection**
   ```
   signal_network/
   └── signals/
   ```

6. **View Data**
   - Right-click `signals` → `Jump to Console`
   - Run query:
   ```javascript
   db.signals.find().sort({timestamp: -1}).limit(10)
   ```

### Alternative: MongoDB Compass
```bash
# Download MongoDB Compass (free)
# Connect to: mongodb://localhost:27017/
# Navigate to: signal_network → signals
```

**✓ Success Criteria:**
- Can see `signal_network` database
- `signals` collection exists
- Documents contain `id`, `timestamp`, `content`, `priority`, etc.
- Newly created signals appear in real-time

---

## ✅ ITEM 4: Understanding Dependency Injection

### The Problem (Without DI)
```python
@router.post("/signals/")
async def ingest_signal(payload: SignalCreate):
    # ❌ Tightly coupled - hard to test
    pipeline = SignalPipeline()  # Direct instantiation
    repo = SignalRepository()     # Direct instantiation
    
    event = SignalEvent(**payload.dict())
    processed = pipeline.run(event)
    await repo.upsert(processed)
    return processed
```

**Issues:**
- Route directly creates dependencies
- Cannot mock for testing
- Changes to service require route changes
- No flexibility in swapping implementations

### The Solution (With DI)
```python
# dependencies.py
class SignalService:
    def __init__(self):
        self.pipeline = SignalPipeline()
        self.repo = SignalRepository()
    
    async def handle_incoming_signal(self, raw_data: dict):
        event = SignalEvent(**raw_data)
        processed = self.pipeline.run(event)
        await self.repo.upsert(processed)
        return processed

def get_signal_service():
    return SignalService()

# signals.py
@router.post("/signals/")
async def ingest_signal(
    payload: SignalCreate,
    service = Depends(get_signal_service)  # ✅ Injected!
):
    result = await service.handle_incoming_signal(payload.dict())
    return result
```

**Benefits:**
- ✅ Loose coupling
- ✅ Easy to test
- ✅ Swappable implementations
- ✅ Single Responsibility Principle

### Testing Example

**Production Code:**
```python
def get_signal_service():
    return SignalService()  # Real implementation
```

**Test Code:**
```python
class MockSignalService:
    async def handle_incoming_signal(self, data):
        # Return predefined test data
        return SignalEvent(
            id="test-123",
            content=data["content"],
            priority=PriorityLevel.HIGH,
            category=SignalCategory.EMERGENCY,
            confidence=0.9,
            processing_trace=[]
        )

def get_mock_service():
    return MockSignalService()

# Override in tests
app.dependency_overrides[get_signal_service] = get_mock_service

# Now all API calls use MockSignalService
# No database needed, tests run instantly!
```

### Swapping Implementations

**Example: Different Repositories**
```python
# Development - MongoDB
class SignalService:
    def __init__(self):
        self.repo = SignalRepository()  # MongoDB

# Testing - In-Memory
class SignalService:
    def __init__(self):
        self.repo = InMemoryRepository()  # Fast, no DB

# Production - PostgreSQL
class SignalService:
    def __init__(self):
        self.repo = PostgresRepository()  # Different DB
```

**Example: Different Rule Engines**
```python
# Production - Full Rules
def get_signal_service():
    service = SignalService()
    service.pipeline = SignalPipeline()  # All rules
    return service

# Demo Mode - Simplified Rules
def get_demo_service():
    service = SignalService()
    service.pipeline = DemoPipeline()  # Fewer rules
    return service

# A/B Testing - Experimental Rules
def get_experimental_service():
    service = SignalService()
    service.pipeline = ExperimentalPipeline()  # New algorithms
    return service
```

### Real-World Scenarios

**1. Unit Testing Routes**
```python
def test_ingest_signal():
    # No database, no external dependencies
    client = TestClient(app)
    app.dependency_overrides[get_signal_service] = get_mock_service
    
    response = client.post("/signals/", json={"content": "test", "source_id": "1"})
    assert response.status_code == 200
```

**2. Performance Testing**
```python
# Use fast in-memory repo for load testing
app.dependency_overrides[get_signal_service] = get_fast_service
# Run 10,000 requests without DB overhead
```

**3. Feature Flags**
```python
def get_signal_service():
    if settings.USE_NEW_ALGORITHM:
        return NewSignalService()  # Experimental
    else:
        return SignalService()  # Stable
```

**✓ Success Criteria:**
- Understand that `Depends()` is FastAPI's dependency injection
- Can explain why it makes testing easier
- Know how to override dependencies in tests
- Recognize the separation between routes and business logic

---

## 🎓 Key Takeaways

1. **Import Structure**: Relative imports (`from ..core`) prevent module errors
2. **Configuration**: `.env` file separates config from code
3. **API Design**: Schemas separate API contracts from domain models
4. **Dependency Injection**: Enables testability and flexibility
5. **Async Operations**: MongoDB operations are non-blocking

---

## 🚀 You're Ready for Week 4!

All checklist items verified! Next up:
- **Week 4**: LLM Intelligence Layer (OpenAI/Ollama)
- **Week 5**: Real-time WebSocket Updates
- **Week 6**: Authentication & Authorization
- **Week 7**: Frontend Integration

---

## 📚 Additional Resources

**FastAPI Docs:**
- Dependency Injection: https://fastapi.tiangolo.com/tutorial/dependencies/
- Testing: https://fastapi.tiangolo.com/tutorial/testing/

**PyCharm Tips:**
- Database Tool: https://www.jetbrains.com/help/pycharm/mongodb.html
- HTTP Client: https://www.jetbrains.com/help/pycharm/http-client-in-product-code-editor.html

**MongoDB:**
- Queries: https://www.mongodb.com/docs/manual/tutorial/query-documents/
- PyMongo: https://pymongo.readthedocs.io/
