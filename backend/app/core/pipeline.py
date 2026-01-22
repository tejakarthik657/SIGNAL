"""
Signal Processing Pipeline with Observer Pattern
Orchestrates rule execution with audit logging and performance tracking.
"""
import time
import logging
from typing import List
from .models import SignalEvent
from .rules import RuleRegistry

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SignalPipeline:
    """
    Orchestrates signal processing through registered rules.
    Implements Observer Pattern for audit trail.
    """
    
    def __init__(self):
        # Automatically load all registered rules
        self._rules = RuleRegistry.get_all_rules()
        logger.info(f"Pipeline initialized with {len(self._rules)} rules")
    
    def run(self, event: SignalEvent) -> SignalEvent:
        """
        Execute all rules in sequence, tracking performance and changes.
        """
        logger.info(f"Processing Signal: {event.id}")
        
        for rule in self._rules:
            start_time = time.perf_counter()
            
            # Capture state before rule execution
            before_priority = event.priority
            before_category = event.category
            
            # Execute rule
            event = rule.execute(event)
            
            # Calculate performance metrics
            duration = time.perf_counter() - start_time
            
            # Observer Pattern: Record transformation
            trace_entry = {
                "rule": rule.name,
                "duration_ms": round(duration * 1000, 4),
                "changes": {}
            }
            
            # Track what changed
            if before_priority != event.priority:
                trace_entry["changes"]["priority"] = {
                    "from": before_priority.name,
                    "to": event.priority.name
                }
            
            if before_category != event.category:
                trace_entry["changes"]["category"] = {
                    "from": before_category.name,
                    "to": event.category.name
                }
            
            event.processing_trace.append(trace_entry)
            logger.debug(f"Rule '{rule.name}' completed in {trace_entry['duration_ms']}ms")
        
        event.is_processed = True
        logger.info(f"Signal {event.id} processed through {len(self._rules)} rules")
        
        return event
