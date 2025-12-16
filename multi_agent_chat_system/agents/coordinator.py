from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.memory_agent import MemoryAgent


class Coordinator:
    def __init__(self):
        self.research = ResearchAgent()
        self.analysis = AnalysisAgent()
        self.memory = MemoryAgent()

    def handle_query(self, query):
        print(f"[Coordinator] Processing query: {query}")

        query_lower = query.lower()

        # 0️⃣ Ignore meaningless / very short inputs
        if len(query_lower.split()) <= 2:
            return "Please ask a clear question."

        # 1️⃣ Use memory ONLY if user explicitly asks for past info
        memory_triggers = [
            "earlier", "previous", "before", "discussed", "last time"
        ]

        if any(word in query_lower for word in memory_triggers):
            memory_result = self.memory.search_memory(query)
            return f"(From Memory) {memory_result}"

        # 2️⃣ Research phase
        research_result = self.research.search(query)

        # 3️⃣ Decide if reasoning / analysis is needed
        analysis_triggers = [
            "analyze", "compare", "advantages", "disadvantages", "difference"
        ]

        if any(word in query_lower for word in analysis_triggers):
            final_answer = self.analysis.analyze(research_result)
        else:
            if research_result["status"] == "found":
                final_answer = research_result["data"]
            else:
                final_answer = research_result["data"]

        # 4️⃣ Store ONLY meaningful answers
        self.memory.store(
            topic=query,
            content=str(final_answer),
            agent="Coordinator",
            confidence=0.9
        )

        return final_answer
