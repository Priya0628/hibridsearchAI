"""
check_data.py
Quick data inspection for sample_data.csv
"""

from src.utils import load_dataset

def main():
    dataset = load_dataset()
    print(f"Rows: {len(dataset)}")
    if dataset:
        print("Columns:", list(dataset[0].keys()))
        print("Sample:")
        for row in dataset[:5]:
            print(row)

if __name__ == "__main__":
    main()
