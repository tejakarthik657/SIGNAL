from core.models import SignalEvent
from core.engine import SignalProcessingEngine
from core.enums import PriorityLevel, SourceType

def test_engine():
    engine = SignalProcessingEngine()

    # Test 1: Normal user reporting a fire
    fire_event = SignalEvent(
        content="There is a fire in the kitchen!",
        source_id="user_123",
        source_type=SourceType.USER
    )
    processed_fire = engine.process(fire_event)
    print(f"🔥 Test 1 (Keyword): Priority is {processed_fire.priority.name}")
    assert processed_fire.priority == PriorityLevel.CRITICAL

    # Test 2: Authority reporting general info
    auth_event = SignalEvent(
        content="Road work on Main St.",
        source_id="police_dept",
        source_type=SourceType.VERIFIED_AUTHORITY
    )
    processed_auth = engine.process(auth_event)
    print(f"🚨 Test 2 (Authority): Priority is {processed_auth.priority.name}")
    assert processed_auth.priority == PriorityLevel.HIGH

if __name__ == "__main__":
    test_engine()
    print("\n✅ Week 1 Core Logic: Validated.")