from .base import BaseRule
from ..models import SignalEvent
from ..enums import PriorityLevel

class EmergencyKeywordRule(BaseRule):
    name = "Emergency Keyword Detector"
    
    KEYWORDS = {
        "fire": PriorityLevel.CRITICAL,
        "accident": PriorityLevel.HIGH,
        "help": PriorityLevel.HIGH,
        "blocked": PriorityLevel.MEDIUM,
        "flood": PriorityLevel.CRITICAL
    }

    def evaluate(self, event: SignalEvent) -> SignalEvent:
        text = event.content.lower()
        for word, level in self.KEYWORDS.items():
            if word in text:
                # Upgrade priority only if the new level is higher
                if level.value > event.priority.value:
                    event.priority = level
                    event.rule_results.append(f"Triggered by keyword: {word}")
        return event

class AuthorityTrustRule(BaseRule):
    name = "Authority Trust Booster"

    def evaluate(self, event: SignalEvent) -> SignalEvent:
        from ..enums import SourceType
        if event.source_type == SourceType.VERIFIED_AUTHORITY:
            event.confidence = 1.0
            event.priority = PriorityLevel.HIGH
            event.rule_results.append("Priority boosted: Verified Authority")
        return event