from abc import ABC, abstractmethod
from ..models import SignalEvent

class BaseRule(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def evaluate(self, event: SignalEvent) -> SignalEvent:
        """
        Takes an event, modifies it based on logic, and returns it.
        Legacy method for backward compatibility.
        """
        pass
    
    def execute(self, event: SignalEvent) -> SignalEvent:
        """
        Enhanced method that calls evaluate for backward compatibility.
        Can be overridden for more advanced rule logic.
        """
        return self.evaluate(event)
        pass