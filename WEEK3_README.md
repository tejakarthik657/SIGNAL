# Week 3: Gateway API - Network-Accessible SIGNAL System

## Overview
Week 3 transforms SIGNAL from a local logic engine into a live, network-accessible system using **FastAPI**. The system now features:
- ✅ **RESTful API** with automatic OpenAPI documentation
- ✅ **Asynchronous request handling** (perfect for MongoDB)
- ✅ **Pydantic validation** for strict data contracts
- ✅ **Health monitoring** endpoints
- ✅ **Dependency injection** for clean service architecture

## Architecture

```
FastAPI Application
       ↓
   API Layer (schemas.py, routes/)
       ↓
  Dependencies (Service Injection)
       ↓
   Core Pipeline (Week 1)
       ↓
  Storage Layer (Week 2)
       ↓
  MongoDB Cluster
```

## Key Components

### 1. API Schemas (`api/schemas.py`)
Separates **Domain Models** (internal) from **API Schemas** (external):
- `SignalCreate`: Input validation (what users send)
- `SignalRead`: Response formatting (what users receive)

### 2. Routes (`api/routes/`)
- **signals.py**: Signal ingestion and feed retrieval
- **health.py**: System diagnostics and monitoring

### 3. Dependencies (`dependencies.py`)
Service injection pattern for clean separation:
- `SignalService`: Orchestrates pipeline and repository
- `get_signal_service()`: Dependency injection function

### 4. Main Application (`main.py`)
FastAPI app with:
- Database lifecycle management (startup/shutdown)
- Router registration
- Automatic API documentation at `/docs`

## Running the Application

### Start the Server
```bash
cd signal_network/backend
uvicorn app.main:app --reload
```

The server will start at: `http://127.0.0.1:8000`

### Access Documentation
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **OpenAPI JSON**: http://127.0.0.1:8000/openapi.json

## API Endpoints

### Core Endpoints
- `GET /` - System status
- `POST /signals/` - Ingest a new signal
- `GET /signals/feed` - Retrieve signal feed (supports priority filtering)

### Health Endpoints
- `GET /health/` - Basic health check
- `GET /health/database` - Database connection status
- `GET /health/system` - System diagnostics and statistics

## Testing the API

### Method 1: PyCharm HTTP Client (Recommended)
1. Open `test_api.http` in PyCharm
2. Click the green play button next to any request
3. View response in split window with headers and timing

### Method 2: Automated Tests
```bash
pytest app/week3_test.py -v
```

### Method 3: Interactive Swagger UI
1. Navigate to http://127.0.0.1:8000/docs
2. Click "Try it out" on any endpoint
3. Fill in parameters and execute

### Method 4: cURL
```bash
# Ingest a signal
curl -X POST "http://localhost:8000/signals/" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Emergency: Chemical spill on Sector 7",
    "source_id": "sensor_99",
    "location": {"lat": 40.7, "lng": -74.0}
  }'

# Get signal feed
curl "http://localhost:8000/signals/feed?priority_min=3"
```

## PyCharm Pro Features

### Endpoints Tool Window
- View: Window → Tool Windows → Endpoints
- Lists all API endpoints automatically
- Click "Run" to test instantly

### Built-in REST Client
- Create `.http` files for API testing
- Execute requests with green play button
- View responses with full headers and timing

### FastAPI Support
- Auto-completion for route decorators
- Parameter type checking
- Pydantic model validation

## Data Flow

### Signal Ingestion
```
POST /signals/
    ↓
SignalCreate schema (Pydantic validation)
    ↓
SignalService.handle_incoming_signal()
    ↓
SignalPipeline.run() (Week 1 rules)
    ↓
SignalRepository.upsert() (Week 2 storage)
    ↓
MongoDB Atlas
    ↓
SignalRead schema (formatted response)
```

## Validation Examples

### Valid Request
```json
{
  "content": "Emergency: Fire at Main Street",
  "source_id": "sensor_001",
  "location": {"lat": 40.7, "lng": -74.0}
}
```

### Invalid Requests (422 Error)
```json
// Empty content
{"content": "", "source_id": "sensor_001"}

// Content too long (>1000 chars)
{"content": "x".repeat(1001), "source_id": "sensor_001"}

// Missing required field
{"content": "Test signal"}
```

## Environment Variables

Ensure `.env` file is configured:
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/
DATABASE_NAME=signal_db
ENVIRONMENT=development
LOG_LEVEL=INFO
```

## Next Steps

### Week 4: LLM Intelligence
- Integrate OpenAI/Claude for content analysis
- Semantic understanding of signal content
- Context-aware categorization

### Week 5: Real-time Features
- WebSocket connections for live updates
- Server-Sent Events (SSE) for feed streaming
- Push notifications

## Troubleshooting

### Database Connection Issues
```bash
# Check database health
curl http://localhost:8000/health/database
```

### Import Errors
```bash
# Ensure you're in the backend directory
cd signal_network/backend

# Run with module syntax
python -m uvicorn app.main:app --reload
```

### Port Already in Use
```bash
# Use a different port
uvicorn app.main:app --reload --port 8001
```

## Success Criteria

✅ FastAPI server starts without errors  
✅ `/docs` endpoint shows interactive API documentation  
✅ Signal ingestion validates and processes correctly  
✅ Signal feed returns prioritized results  
✅ Health endpoints report system status  
✅ Week 3 tests pass (`pytest app/week3_test.py`)

---

**Status**: Week 3 Complete ✅  
**Next**: Week 4 - LLM Intelligence Layer
