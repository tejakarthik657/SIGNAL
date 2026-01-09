from typing import List
from .models import SignalEvent
from .rules.base import BaseRule
from .rules.priority_rules import EmergencyKeywordRule, AuthorityTrustRule

class SignalProcessingEngine:
    def __init__(self):
        # The order of rules matters!
        self.rules: List[BaseRule] = [
            EmergencyKeywordRule(),
            AuthorityTrustRule()
        ]

    def process(self, event: SignalEvent) -> SignalEvent:
        for rule in self.rules:
            event = rule.evaluate(event)
        
        event.is_processed = True
        return event
    

    from .models import SignalEvent
from .rules.priority_rules import EmergencyKeywordRule, AuthorityTrustRule
from storage.repository import SignalRepository

class SignalProcessingEngine:
    def __init__(self):
        self.rules = [EmergencyKeywordRule(), AuthorityTrustRule()]
        self.repo = SignalRepository()

    async def process_and_save(self, event: SignalEvent) -> SignalEvent:
        # 1. Run through Week 1 Rules
        for rule in self.rules:
            event = rule.evaluate(event)
        
        event.is_processed = True
        
        # 2. Persist to MongoDB Cluster
        await self.repo.save_signal(event)
        
        return event