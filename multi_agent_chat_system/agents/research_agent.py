from memory.knowledge_base import KnowledgeBase

class ResearchAgent:
    def __init__(self):
        self.kb = KnowledgeBase()

    def search(self, query):
        print("[ResearchAgent] Searching knowledge base...")
        result = self.kb.search(query)

        if result:
            return {
                "status": "found",
                "data": result
            }

        return {
            "status": "not_found",
            "data": "No relevant knowledge found"
        }
