from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class VectorStore:
    def __init__(self):
        self.documents = []
        self.vectorizer = TfidfVectorizer()

    def add(self, topic, content):
        self.documents.append(f"{topic} {content}")

    def search(self, query):
        if not self.documents:
            return "No memory available"

        vectors = self.vectorizer.fit_transform(self.documents + [query])
        similarity = cosine_similarity(vectors[-1], vectors[:-1])
        index = similarity.argmax()
        return self.documents[index]
