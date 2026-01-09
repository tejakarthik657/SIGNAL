from typing import List, Optional
from uuid import UUID
from core.models import SignalEvent
from .database import db_manager

class SignalRepository:
    def __init__(self):
        self.collection = db_manager.get_collection("signals")

    async def save_signal(self, event: SignalEvent):
        """Saves or updates a signal in the database."""
        # Convert Pydantic model to Dict for Mongo
        # Use mode='json' to serialize UUID and datetime properly
        data = event.model_dump(mode='json')
        # Mongo needs string IDs or specific BSON IDs; we'll store UUID as string
        data["_id"] = str(event.id)
        
        await self.collection.replace_one(
            {"_id": str(event.id)},
            data,
            upsert=True
        )

    async def get_all_signals(self, limit: int = 50) -> List[SignalEvent]:
        """Returns signals sorted by priority (Descending) and time."""
        signals = []
        cursor = self.collection.find().sort([
            ("priority", -1), 
            ("timestamp", -1)
        ]).limit(limit)
        
        async for doc in cursor:
            # Remove mongo internal _id before parsing back to Pydantic
            doc.pop("_id", None)
            signals.append(SignalEvent(**doc))
        return signals

    async def get_signal_by_id(self, signal_id: UUID) -> Optional[SignalEvent]:
        doc = await self.collection.find_one({"_id": str(signal_id)})
        if doc:
            doc.pop("_id", None)
            return SignalEvent(**doc)
        return None