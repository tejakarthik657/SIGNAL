from typing import List, Optional
from uuid import UUID
from ..core.models import SignalEvent
from .mongodb import db
from ..config import settings

class SignalRepository:
    """
    Data Access Object (DAO) for Signal persistence.
    Uses Dependency Injection pattern - receives database from MongoDB singleton.
    """
    
    def __init__(self):
        self.collection = db.get_database()["signals"]

    async def save_signal(self, event: SignalEvent):
        """Saves or updates a signal in the database (legacy method)."""
        await self.upsert(event)
    
    async def upsert(self, event: SignalEvent):
        """High-performance upsert using the ID as the key."""
        data = event.model_dump(mode='json')
        
        await self.collection.update_one(
            {"id": str(event.id)},
            {"$set": data},
            upsert=True
        )

    async def get_all_signals(self, limit: int = 50) -> List[SignalEvent]:
        """Returns signals sorted by priority (Descending) and time."""
        return await self.find_recent(priority_threshold=0, limit=limit)
    
    async def find_recent(self, priority_threshold: int = 0, limit: int = 100) -> List[SignalEvent]:
        """Find recent signals above a priority threshold."""
        cursor = self.collection.find(
            {"priority": {"$gte": priority_threshold}}
        ).sort("timestamp", -1).limit(limit)
        
        signals = []
        async for doc in cursor:
            doc.pop("_id", None)
            signals.append(SignalEvent(**doc))
        return signals

    async def get_signal_by_id(self, signal_id: UUID) -> Optional[SignalEvent]:
        doc = await self.collection.find_one({"_id": str(signal_id)})
        if doc:
            doc.pop("_id", None)
            return SignalEvent(**doc)
        return None
    
    async def count_all(self) -> int:
        """Returns the total count of signals in the database."""
        return await self.collection.count_documents({})
