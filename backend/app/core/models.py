from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional, Dict, Any
from .enums import PriorityLevel, SignalCategory, SourceType

class SignalEvent(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    # Raw Input
    content: str
    source_id: str
    source_type: SourceType = SourceType.USER
    location: Optional[Dict[str, float]] = None  # {"lat": 0.0, "lng": 0.0}
    
    # Processed Metadata (Calculated by Rules)
    category: SignalCategory = SignalCategory.GENERAL
    priority: PriorityLevel = PriorityLevel.LOW
    confidence: float = 1.0  # 0.0 to 1.0
    tags: list[str] = []
    
    # Internal Tracking
    is_processed: bool = False
    rule_results: list[str] = []  # Names of rules that triggered
    processing_trace: list[Dict[str, Any]] = []  # Audit trail of transformations