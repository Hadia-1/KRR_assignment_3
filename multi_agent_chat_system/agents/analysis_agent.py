class AnalysisAgent:
    def analyze(self, research_data):
        print("[AnalysisAgent] Reasoning over data...")

        if research_data["status"] != "found":
            return "I don't have enough information to analyze this topic."

        content = list(research_data["data"].values())[0]

        if "advantages" in content and "disadvantages" in content:
            return (
                f"Advantages: {', '.join(content['advantages'])}. "
                f"Disadvantages: {', '.join(content['disadvantages'])}."
            )

        if "types" in content:
            return f"Main types include: {', '.join(content['types'])}."

        return str(content)
