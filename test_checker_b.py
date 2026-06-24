import json

with open(
    "data/collection_b.jsonl",
    "r",
    encoding="utf-8"
) as f:

    first = json.loads(
        next(f)
    )

print(
    first["metadata"]
)