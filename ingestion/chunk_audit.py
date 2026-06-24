from loader import load_jsonl
from chunker import chunk_text

COLLECTION_A = "data/collection_a_clean.jsonl"

print("Loading Collection A...")

records = load_jsonl(
    COLLECTION_A,
    "A"
)

original = len(records)

chunked_total = 0

large_records = 0

for record in records:

    chunks = chunk_text(
        record["text"]
    )

    chunked_total += len(chunks)

    if len(chunks) > 1:
        large_records += 1

print("\nRESULTS")
print("=" * 50)

print(
    "Original Records:",
    original
)

print(
    "Chunked Records :",
    chunked_total
)

print(
    "Expanded Records:",
    large_records
)

print(
    "Increase Factor :",
    round(
        chunked_total / original,
        2
    )
)