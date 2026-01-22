"""
Rule Registry Pattern
Automatically discovers and registers all rules for the pipeline.
"""
from typing import List, Type
from .base import BaseRule
from .priority_rules import EmergencyKeywordRule, AuthorityTrustRule

class RuleRegistry:
    """Central registry for all signal processing rules."""
    
    _rules: List[Type[BaseRule]] = []
    
    @classmethod
    def register(cls, rule_class: Type[BaseRule]):
        """Register a rule class."""
        if rule_class not in cls._rules:
            cls._rules.append(rule_class)
        return rule_class
    
    @classmethod
    def get_all_rules(cls) -> List[BaseRule]:
        """Instantiate and return all registered rules."""
        return [rule_class() for rule_class in cls._rules]
    
    @classmethod
    def clear(cls):
        """Clear all registered rules (useful for testing)."""
        cls._rules.clear()

# Auto-register existing rules
RuleRegistry.register(EmergencyKeywordRule)
RuleRegistry.register(AuthorityTrustRule)

__all__ = ['BaseRule', 'RuleRegistry', 'EmergencyKeywordRule', 'AuthorityTrustRule']
