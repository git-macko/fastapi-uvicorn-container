# app/storage.py
from threading import Lock
from collections import defaultdict
from .models import Event
from typing import List, Optional, Dict

class InMemoryStore:
    def __init__(self):
        self._lock = Lock()
        self._events: List[Event] = []

    def add(self, event: Event):
        with self._lock:
            self._events.append(event)

    def list(self, type: Optional[str]=None, user: Optional[str]=None) -> List[Event]:
        with self._lock:
            results = self._events
            if type:
                results = [e for e in results if e.type == type]
            if user:
                results = [e for e in results if e.user == user]
            return list(results)

    def stats(self) -> Dict[str, int]:
        counts = defaultdict(int)
        with self._lock:
            for e in self._events:
                counts[e.type] += 1
        return dict(counts)

# factory for swapping implementation later
store = InMemoryStore()