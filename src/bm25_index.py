"""
bm25_index.py
Keyword search using BM25.
"""

from rank_bm25 import BM25Okapi

from src.utils import load_dataset, simple_tokenize

def simple_tokenize(text):
    return text.lower().split()

class BM25Index:
    def __init__(self):
        self.dataset = load_dataset()
        self.corpus = [item["text"] for item in self.dataset]
        self.tokenized_corpus = [simple_tokenize(doc) for doc in self.corpus]
        self.bm25 = BM25Okapi(self.tokenized_corpus)

    def search(self, query, k=5):
        tokenized_query = simple_tokenize(query)
        scores = self.bm25.get_scores(tokenized_query)
        top_k_idx = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [{
            "id": self.dataset[i]["id"],
            "title": self.dataset[i]["title"],
            "text": self.dataset[i]["text"],
            "category": self.dataset[i]["category"],
            "updated_at": self.dataset[i]["updated_at"],
            "score": scores[i],
            "where": "bm25"
        } for i in top_k_idx]

# Example usage
if __name__ == "__main__":
    idx = BM25Index()
    results = idx.search("modernization", k=2)
    print(results)
