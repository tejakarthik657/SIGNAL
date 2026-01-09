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