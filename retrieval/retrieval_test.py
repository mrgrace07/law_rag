from qdrant_client import QdrantClient
from ingestion.embedder import embed_texts

# ==========================================
# QDRANT
# ==========================================

client = QdrantClient(
    path="./qdrant_data"
)

# ==========================================
# QUERY
# ==========================================

query = "Title and extent of operation of the Code"

print("\nEmbedding query...\n")

query_vector = embed_texts(
    [query]
)[0]

# ==========================================
# SEARCH
# ==========================================

results = client.query_points(
    collection_name="statutes",
    query=query_vector.tolist(),
    limit=5
)

print("\nTOP RESULTS")
print("=" * 80)

for point in results.points:

    payload = point.payload

    print(
        "\nScore:",
        round(point.score, 4)
    )

    print(
        "Chunk ID:",
        payload.get(
            "chunk_id",
            "N/A"
        )
    )

    print(
        "\nText:"
    )

    print(
        payload.get(
            "text",
            ""
        )[:300]
    )

    print(
        "\n" + "-" * 80
    )

client.close()