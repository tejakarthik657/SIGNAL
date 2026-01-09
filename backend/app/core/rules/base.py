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
        """
        pass