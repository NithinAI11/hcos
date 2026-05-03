# ===== File: app/orchestrator/stream_manager.py =====
import asyncio
from collections import defaultdict
from typing import Dict, List

class StreamManager:
    def __init__(self):
        self.subscribers: Dict[str, List[asyncio.Queue]] = defaultdict(list)
        self.history: Dict[str, List[dict]] = defaultdict(list)

    async def subscribe(self, patient_id: str) -> asyncio.Queue:
        queue = asyncio.Queue()
        # Flush existing history for this run so the UI catches up instantly
        for msg in self.history.get(patient_id,[]):
            queue.put_nowait(msg)
        self.subscribers[patient_id].append(queue)
        return queue

    def unsubscribe(self, patient_id: str, queue: asyncio.Queue):
        if patient_id in self.subscribers and queue in self.subscribers[patient_id]:
            self.subscribers[patient_id].remove(queue)

    def clear_history(self, patient_id: str):
        self.history[patient_id] =[]

    def push_sync(self, patient_id: str, message: dict):
        """Thread-safe push from LangGraph nodes to async WebSockets."""
        self.history[patient_id].append(message)
        try:
            loop = asyncio.get_running_loop()
            for q in self.subscribers.get(patient_id,[]):
                loop.call_soon_threadsafe(q.put_nowait, message)
        except RuntimeError:
            pass

stream_manager = StreamManager()