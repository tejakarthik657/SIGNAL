from enum import Enum

class PriorityLevel(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

class SignalCategory(Enum):
    GENERAL = "general"
    TRAFFIC = "traffic"
    SAFETY = "safety"
    CROWD = "crowd"
    WEATHER = "weather"
    HEALTH = "health"

class SourceType(Enum):
    USER = "user"
    SENSOR = "sensor"
    SYSTEM = "system"
    VERIFIED_AUTHORITY = "authority"