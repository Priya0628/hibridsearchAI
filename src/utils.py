"""
utils.py
Helper functions for data loading and processing.
"""

def load_dataset():
    # Load from sample_data.csv
    import csv
    dataset = []
    with open('data/sample_data.csv', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Map columns to expected keys
            dataset.append({
                "id": row["id"],
                "title": row["title"],
                "text": row["summary"],
                "category": row["category"],
                "updated_at": row["updated_at"]
            })
    return dataset

def simple_tokenize(text):
    return text.lower().split()

def minmax(scores):
    if not scores:
        return []
    min_score = min(scores)
    max_score = max(scores)
    return [(s - min_score) / (max_score - min_score) if max_score > min_score else 0 for s in scores]
