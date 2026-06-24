# ingestion/loader.py

import json
from pathlib import Path


def load_jsonl(path, collection_name):
    """
    Load a JSONL file and standardize records.

    Returns:
    [
        {
            "collection": "A",
            "chunk_id": "...",
            "text": "...",
            "metadata": {...}
        }
    ]
    """

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path.resolve()}"
        )

    records = []

    with open(path, "r", encoding="utf-8") as f:

        for line_number, line in enumerate(f, start=1):

            line = line.strip()

            if not line:
                continue

            try:
                obj = json.loads(line)

                records.append({

                    "collection": collection_name,

                    "chunk_id": obj.get("chunk_id"),

                    "text": obj.get("text", ""),

                    "metadata": obj.get("metadata", {})

                })

            except Exception as e:

                print(
                    f"[ERROR] Line {line_number}: {e}"
                )

    return records


def print_sample(records, n=3):
    """
    Print sample records.
    """

    print("\n" + "=" * 80)
    print("SAMPLE RECORDS")
    print("=" * 80)

    for i, record in enumerate(records[:n], start=1):

        print(f"\nRecord {i}")

        print(
            "Collection:",
            record["collection"]
        )

        print(
            "Chunk ID:",
            record["chunk_id"]
        )

        print(
            "Text Preview:"
        )

        print(
            record["text"][:300]
        )

        print(
            "\nMetadata Keys:"
        )

        print(
            list(
                record["metadata"].keys()
            )
        )

        print("-" * 80)


if __name__ == "__main__":

    COLLECTION_A_PATH = "data/collection_a_clean.jsonl"

    print("\nLoading Collection A...\n")

    records = load_jsonl(
        COLLECTION_A_PATH,
        "A"
    )

    print(
        f"Loaded {len(records):,} records"
    )

    print(
        f"First Chunk ID: "
        f"{records[0]['chunk_id']}"
    )

    print_sample(records, n=2)