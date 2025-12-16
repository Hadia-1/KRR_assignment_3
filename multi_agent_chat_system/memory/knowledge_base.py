class KnowledgeBase:
    def __init__(self):
        self.data = {
            "neural networks": {
                "definition": "Neural networks are computational models inspired by the human brain.",
                "types": ["CNN", "RNN", "Transformer", "MLP"]
            },
            "transformer": {
                "definition": "Transformers are deep learning models based on self-attention.",
                "advantages": ["Parallelism", "Scalability"],
                "disadvantages": ["High computation cost"]
            },
            "reinforcement learning": {
                "definition": "Learning by interacting with an environment.",
                "algorithms": ["Q-Learning", "Policy Gradients", "Actor-Critic"]
            }
        }

    def search(self, query):
        for key in self.data:
            if key in query.lower():
                return {key: self.data[key]}
        return None
