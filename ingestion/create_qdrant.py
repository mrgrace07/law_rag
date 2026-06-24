from qdrant_client import QdrantClient
from qdrant_client.models import (
    VectorParams,
    Distance
)

QDRANT_PATH = "./qdrant_data"

client = QdrantClient(
    path=QDRANT_PATH
)

COLLECTIONS = [
    "statutes",
    "explanations",
    "judgments"
]

VECTOR_SIZE = 768

for collection_name in COLLECTIONS:

    existing = [
        c.name
        for c in client.get_collections().collections
    ]

    if collection_name in existing:

        print(
            f"[SKIP] {collection_name}"
        )

        continue

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )

    print(
        f"[CREATED] {collection_name}"
    )

client.close()

print("\nDone")