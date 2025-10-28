"""
hybrid_search.py
Combines BM25 and SBERT results for hybrid search.
"""

from src.bm25_index import BM25Index
from src.sbert_index import SBERTIndex

def hybrid_search(query, k=5, w_bm25=0.3, w_sbert=0.7):
    bm25 = BM25Index()
    sbert = SBERTIndex()
    bm25_results = bm25.search(query, k*5)
    sbert_results = sbert.search(query, k*5)
    # Merge results by id
    scores = {}
    for item in bm25_results:
        scores[item["id"]] = {
            "bm25": item["score"],
            "sbert": 0,
            "item": item
        }
    for item in sbert_results:
        if item["id"] in scores:
            scores[item["id"]]["sbert"] = item["score"]
        else:
            scores[item["id"]] = {
                "bm25": 0,
                "sbert": item["score"],
                "item": item
            }
    # Normalize scores
    bm25_max = max([v['bm25'] for v in scores.values()] or [1])
    sbert_max = max([v['sbert'] for v in scores.values()] or [1])
    results = []
    for v in scores.values():
        bm25_norm = v['bm25'] / bm25_max if bm25_max else 0
        sbert_norm = v['sbert'] / sbert_max if sbert_max else 0
        final_score = w_bm25 * bm25_norm + w_sbert * sbert_norm
        result = v['item'].copy()
        result['bm25_score'] = bm25_norm
        result['sbert_score'] = sbert_norm
        result['score'] = final_score
        results.append(result)
    results.sort(key=lambda x: x['score'], reverse=True)
    return results[:k]

# Example usage
if __name__ == "__main__":
    results = hybrid_search("modernization", k=2)
    print(results)
