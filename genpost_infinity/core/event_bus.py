"""
Event Bus - Internal messaging system for decoupled communication
"""

from typing import Callable, Dict, List, Any
from collections import defaultdict
import asyncio
from datetime import datetime


class EventBus:
    """Publish-subscribe event bus for internal communication"""
    
    def __init__(self):
        self._subscribers: Dict[str, List[Callable]] = defaultdict(list)
        self._async_subscribers: Dict[str, List[Callable]] = defaultdict(list)
        self._event_history: List[Dict] = []
        self._max_history = 1000
    
    def subscribe(self, event_type: str, callback: Callable):
        """Subscribe to an event type"""
        self._subscribers[event_type].append(callback)
        return lambda: self.unsubscribe(event_type, callback)
    
    def subscribe_async(self, event_type: str, callback: Callable):
        """Subscribe to an event type with async callback"""
        self._async_subscribers[event_type].append(callback)
        return lambda: self.unsubscribe_async(event_type, callback)
    
    def unsubscribe(self, event_type: str, callback: Callable):
        """Unsubscribe from an event type"""
        if callback in self._subscribers[event_type]:
            self._subscribers[event_type].remove(callback)
    
    def unsubscribe_async(self, event_type: str, callback: Callable):
        """Unsubscribe async callback"""
        if callback in self._async_subscribers[event_type]:
            self._async_subscribers[event_type].remove(callback)
    
    def publish(self, event_type: str, data: Any = None):
        """Publish an event to all subscribers"""
        event = {
            'type': event_type,
            'data': data,
            'timestamp': datetime.now().isoformat()
        }
        
        # Store in history
        self._event_history.append(event)
        if len(self._event_history) > self._max_history:
            self._event_history = self._event_history[-self._max_history:]
        
        # Call sync subscribers
        for callback in self._subscribers.get(event_type, []):
            try:
                callback(event)
            except Exception as e:
                print(f"❌ Error in event subscriber: {e}")
        
        # Call async subscribers (fire and forget)
        for callback in self._async_subscribers.get(event_type, []):
            try:
                asyncio.create_task(callback(event))
            except Exception as e:
                print(f"❌ Error in async event subscriber: {e}")
    
    async def publish_async(self, event_type: str, data: Any = None):
        """Publish an event asynchronously"""
        event = {
            'type': event_type,
            'data': data,
            'timestamp': datetime.now().isoformat()
        }
        
        self._event_history.append(event)
        if len(self._event_history) > self._max_history:
            self._event_history = self._event_history[-self._max_history:]
        
        # Await all async subscribers
        tasks = []
        for callback in self._async_subscribers.get(event_type, []):
            try:
                tasks.append(callback(event))
            except Exception as e:
                print(f"❌ Error queuing async event: {e}")
        
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        
        # Also call sync subscribers
        for callback in self._subscribers.get(event_type, []):
            try:
                callback(event)
            except Exception as e:
                print(f"❌ Error in sync event subscriber: {e}")
    
    def get_history(self, event_type: str = None, limit: int = 100) -> List[Dict]:
        """Get event history"""
        history = self._event_history
        if event_type:
            history = [e for e in history if e['type'] == event_type]
        return history[-limit:]
    
    def clear_history(self):
        """Clear event history"""
        self._event_history.clear()
    
    def get_subscriber_count(self, event_type: str = None) -> int:
        """Get total subscriber count"""
        if event_type:
            return len(self._subscribers.get(event_type, [])) + len(self._async_subscribers.get(event_type, []))
        return sum(len(subs) for subs in self._subscribers.values()) + \
               sum(len(subs) for subs in self._async_subscribers.values())


# Global event bus instance
event_bus = EventBus()


def get_event_bus() -> EventBus:
    """Get the global event bus"""
    return event_bus
