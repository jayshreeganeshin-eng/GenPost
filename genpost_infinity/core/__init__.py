"""
GenPost Infinity - Core Package
The ultimate free social media automation engine
"""

__version__ = "1.0.0"
__author__ = "GenPost Infinity Community"
__license__ = "MIT"
__description__ = "Free to Free, Online to Online, Generate to Post!"

from .engine import InfinityEngine
from .state_manager import StateManager
from .event_bus import EventBus

__all__ = [
    "InfinityEngine",
    "StateManager", 
    "EventBus",
]
