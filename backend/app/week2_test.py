import asyncio
from core.models import SignalEvent
from core.engine import SignalProcessingEngine
from storage.repository import SignalRepository
import uuid

async def test_persistence():
    print("🛰️ Testing Persistence Layer...")
    engine = SignalProcessingEngine()
    repo = SignalRepository()

    # Create a unique test signal
    test_id = uuid.uuid4()
    event = SignalEvent(
        id=test_id,
        content="Testing Cluster Persistence: Severe Storm Alert!",
        source_id="weather_bot_1"
    )

    # Process (this now saves to Mongo)
    await engine.process_and_save(event)
    print(f"✅ Signal {test_id} processed and sent to Cluster.")

    # Retrieve from DB to verify
    retrieved = await repo.get_signal_by_id(test_id)
    if retrieved and "Storm" in retrieved.content:
        print(f"✅ Verification Successful: Found signal in DB with priority {retrieved.priority.name}")
    else:
        print("❌ Verification Failed: Signal not found in DB.")

if __name__ == "__main__":
    asyncio.run(test_persistence())