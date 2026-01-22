from .core.pipeline import SignalPipeline
from .storage.repository import SignalRepository


# We define a Service class to wrap our logic
class SignalService:
    def __init__(self):
        self.pipeline = SignalPipeline()
        self.repo = SignalRepository()

    async def handle_incoming_signal(self, raw_data: dict):
        from .core.models import SignalEvent
        event = SignalEvent(**raw_data)
        processed_event = self.pipeline.run(event)
        await self.repo.upsert(processed_event)
        return processed_event


# This ensures a fresh service instance for every API call
def get_signal_service():
    return SignalService()
