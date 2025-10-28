"""
sbert_index.py
Semantic search using SBERT and caching logic.
"""

import numpy as np
from sentence_transformers import SentenceTransformer

from src.utils import load_dataset

class SBERTIndex:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dataset = load_dataset()
        self.corpus = [item["text"] for item in self.dataset]
        self.embeddings = self.model.encode(self.corpus)
        # Optionally cache embeddings to disk
        np.save('data/embeddings.npy', self.embeddings)

    def search(self, query, k=5):
        query_emb = self.model.encode([query])[0]
        scores = np.dot(self.embeddings, query_emb) / (np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_emb))
        top_k_idx = np.argsort(scores)[-k:][::-1]
        return [{
            "id": self.dataset[i]["id"],
            "title": self.dataset[i]["title"],
            "text": self.dataset[i]["text"],
            "category": self.dataset[i]["category"],
            "updated_at": self.dataset[i]["updated_at"],
            "score": scores[i],
            "where": "sbert"
        } for i in top_k_idx]

# Example usage
if __name__ == "__main__":
    idx = SBERTIndex()
    results = idx.search("modernization", k=2)
    print(results)
