from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

from loader import load_jsonl
from embedder import embed_texts

# ==========================================
# CONFIG
# ==========================================

QDRANT_PATH = "./qdrant_data"

COLLECTION_A = "data/collection_a_clean.jsonl"
COLLECTION_B = "data/collection_b.jsonl"
COLLECTION_C = "data/collection_c.jsonl"

# ==========================================
# QDRANT
# ==========================================

client = QdrantClient(
    path=QDRANT_PATH
)

# ==========================================
# LOAD SMALL SAMPLES
# ==========================================

print("\nLoading samples...\n")

a_records = load_jsonl(
    COLLECTION_A,
    "A"
)[:10]

b_records = load_jsonl(
    COLLECTION_B,
    "B"
)[:10]

c_records = load_jsonl(
    COLLECTION_C,
    "C"
)[:10]

print(
    f"A: {len(a_records)} | "
    f"B: {len(b_records)} | "
    f"C: {len(c_records)}"
)

# ==========================================
# INSERT FUNCTION
# ==========================================

def insert_records(
    records,
    collection_name
):

    texts = [
        r["text"]
        for r in records
    ]

    vectors = embed_texts(
        texts
    )

    points = []

    for idx, (
        record,
        vector
    ) in enumerate(
        zip(records, vectors)
    ):

        points.append(

            PointStruct(

                id=idx,

                vector=vector.tolist(),

                payload={

                    "chunk_id":
                    record["chunk_id"],

                    "text":
                    record["text"],

                    "metadata":
                    record["metadata"]
                }
            )
        )

    client.upsert(
        collection_name=
        collection_name,

        points=points
    )

    print(
        f"Inserted "
        f"{len(points)} "
        f"into "
        f"{collection_name}"
    )

# ==========================================
# INSERT
# ==========================================

insert_records(
    a_records,
    "statutes"
)

insert_records(
    b_records,
    "explanations"
)

insert_records(
    c_records,
    "judgments"
)

# ==========================================
# SEARCH TEST
# ==========================================

print("\nRunning search test...\n")

query = (
    "punishment for murder"
)

query_vector = embed_texts(
    [query]
)[0]

results = client.search(
    collection_name=
    "statutes",

    query_vector=
    query_vector.tolist(),

    limit=3
)

print("\nTOP RESULTS\n")

for r in results:

    print(
        "\nScore:",
        round(
            r.score,
            4
        )
    )

    print(
        "Chunk:",
        r.payload[
            "chunk_id"
        ]
    )

    print(
        r.payload[
            "text"
        ][:250]
    )

client.close()

print("\nSmoke Test Complete")