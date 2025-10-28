"""
run_query.py
Interactive CLI for hybrid search.
"""

from src.hybrid_search import hybrid_search

def main():
    print("Hybrid Search CLI")
    while True:
        query = input("Enter your query (or 'exit' to quit): ")
        if query.lower() == 'exit':
            break
        results = hybrid_search(query, k=5)
        for i, rec in enumerate(results, 1):
            print(f"{i}. {rec['title']} (Score: {rec['score']:.3f})")
            print(f"   Category: {rec['category']}")
            print(f"   Summary: {rec['text']}")
            print(f"   Updated: {rec['updated_at']}")
            print()

if __name__ == "__main__":
    main()
