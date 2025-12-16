from datetime import datetime
from memory.vector_store import VectorStore


class MemoryAgent:
    def __init__(self):
        self.memory = []
        self.vector_store = VectorStore()

    def store(self, topic, content, agent, confidence):
        # ❌ Do not store useless / failed answers
        if "No relevant knowledge found" in str(content):
            return

        record = {
            "timestamp": datetime.now().isoformat(),
            "topic": topic,
            "content": content,
            "agent": agent,
            "confidence": confidence
        }

        self.memory.append(record)
        self.vector_store.add(topic, content)
        print("[MemoryAgent] Stored knowledge")

    def search_memory(self, query):
        print("[MemoryAgent] Searching memory...")

        result = self.vector_store.search(query)

        if "No relevant knowledge found" in str(result):
            return "No memory available"

        return result
