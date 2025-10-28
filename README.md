# Insights Search (BM25 + SBERT Hybrid)

A lightweight hybrid search over policy/event content that combines BM25 keyword scoring and SBERT semantic similarity. Configurable to read from MySQL (preferred) or a CSV fallback. Outputs ranked `policy_id` values (from your chosen DB table) with scores and a link.

## Quick start

Prerequisites
- Python 3.10+ (tested with 3.12)
- MySQL server (only if using DB mode)

Setup
1) Create and activate a virtual environment
- macOS/Linux:
  - cd insights
  - python -m venv venv
  - source venv/bin/activate
2) Install dependencies
- pip install -r requirements.txt
3) Configure environment (.env)
- Copy and edit `.env` in the `insights/` folder. Example:
```
DB_URL=mysql+pymysql://root:YOUR%40PASSWORD@localhost/ORIONIQ
DB_TABLE=insights   # or events, selected_event_focus
W_BM25=0.30         # BM25 weight
W_SBERT=0.70        # SBERT weight
CSV_PATH=data/sample_data.csv  # CSV fallback if DB not set/available
```

## Data sources

The loader tries DB first if `DB_URL` is set, otherwise uses CSV.
- MySQL tables: see code for details
- CSV fallback: `data/sample_data.csv`

## Running a query (CLI)
- python src/run_query.py
- Enter any query at the prompt. The app prints an explain view and JSON output.

## Output schema

```
{
  "query": "...",
  "results": [
    {
      "rank": 1,
      "policy_id": "<id>",
      "title": "...",
      "snippet": "...",
      "score": 0.0..1.0,
      "bm25_score": 0.0..1.0,
      "sbert_score": 0.0..1.0,
      "category": "..."
    },
    ...
  ]
}
```

## Algorithm Overview

The hybrid search algorithm combines keyword-based and semantic search to deliver highly relevant results:

1. **Corpus Loading**
   - The dataset is loaded from either a MySQL database (preferred) or a CSV file using `src.utils.load_dataset()`.
   - Each record is normalized to include fields like `id`, `title`, `text` (from `summary`), `category`, and `updated_at`.

2. **BM25 Keyword Search**
   - The BM25 index is built over tokenized text using `rank_bm25.BM25Okapi`.
   - For each query, BM25 returns top matches based on keyword relevance.

3. **SBERT Semantic Search**
   - SBERT (`sentence-transformers/all-MiniLM-L6-v2`) generates embeddings for all records.
   - Embeddings are cached in `data/embeddings.npy` for fast retrieval.
   - For each query, SBERT computes cosine similarity to find semantically similar records.

4. **Result Fusion and Scoring**
   - Both BM25 and SBERT return their top results (overfetching by a factor, e.g., `k*5`).
   - Results are merged on `id`.
   - Scores from both methods are normalized to the range [0, 1].
   - The final score for each record is computed as:
     $\text{final\_score} = W_{BM25} \times \text{bm25\_norm} + W_{SBERT} \times \text{sbert\_norm}$
     where $W_{BM25}$ and $W_{SBERT}$ are configurable weights from `.env`.

5. **Semantic Filtering and Output**
   - A semantic filter is applied (`sbert_norm > 0.10`) to ensure results are meaningfully related to the query.
   - If filtering would yield no results, a safe fallback returns the top matches.
   - The final output includes ranked records with `policy_id`, `title`, `snippet`, scores, and `category`.

## Future Improvements

- **Database Integration:**
  - Add support for more databases (e.g., PostgreSQL, SQLite) and advanced query options.
- **Spell Checkers:**
  - Integrate spell correction and fuzzy matching to improve query robustness and user experience.
- **Retention Policy:**
  - Implement data retention and archiving policies for managing historical records and compliance.
- **Enhanced UI:**
  - Build a web-based or dashboard interface for easier interaction and visualization.
- **Performance Optimization:**
  - Use FAISS or similar libraries for faster semantic search on large datasets.
- **Security & Access Control:**
  - Add authentication, authorization, and audit logging for enterprise use.

---
This project is ready to push to GitHub. Please ensure `.env` and other sensitive files are excluded as per `.gitignore`.
