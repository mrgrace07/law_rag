import json
import os
import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from ingestion.enrich_b import (
    build_b_embedding_text
)

from config import (
    COLLECTION_A,
    COLLECTION_B,
    COLLECTION_C,
    QDRANT_PATH,
    BATCH_SIZE,
    UPSERT_BATCH,
    CHECKPOINT_DIR
)

from ingestion.loader import load_jsonl
from ingestion.chunker import expand_record
from ingestion.embedder import embed_texts


# =====================================
# CHECKPOINTS
# =====================================

def checkpoint_file(name):
    return os.path.join(
        CHECKPOINT_DIR,
        f"{name}.json"
    )


def save_checkpoint(
    collection_name,
    index
):

    path = checkpoint_file(
        collection_name
    )

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            {"index": index},
            f
        )


def load_checkpoint(
    collection_name
):

    path = checkpoint_file(
        collection_name
    )

    if not os.path.exists(path):
        return 0

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(
            f
        )["index"]


# =====================================
# QDRANT
# =====================================

client = QdrantClient(
    path=QDRANT_PATH
)


# =====================================
# INGESTION
# =====================================

def ingest_collection(
    records,
    qdrant_collection,
    checkpoint_name
):

    start_index = load_checkpoint(
        checkpoint_name
    )

    print(
        f"\nResuming {checkpoint_name}"
        f" from {start_index}"
    )

    records = records[start_index:]

    processed = start_index

    for batch_start in range(
        0,
        len(records),
        UPSERT_BATCH
    ):

        batch_records = records[
            batch_start:
            batch_start + UPSERT_BATCH
        ]

        # =====================================
        # EXPLANATIONS USE ENRICHED TEXT
        # =====================================

        if qdrant_collection == "explanations":

            texts = [

                build_b_embedding_text(
                    r
                )

                for r in batch_records
            ]

        else:

            texts = [

                r["text"]

                for r in batch_records
            ]

        # =====================================
        # EMBEDDINGS
        # =====================================

        vectors = embed_texts(
            texts
        )

        points = []

        for record, vector in zip(
            batch_records,
            vectors
        ):

            points.append(

                PointStruct(

                    id=str(
                        uuid.uuid4()
                    ),

                    vector=vector.tolist(),

                    payload={

                        "chunk_id":
                        record["chunk_id"],

                        "collection":
                        record["collection"],

                        "text":
                        record["text"],

                        "metadata":
                        record["metadata"]

                    }
                )
            )

        # =====================================
        # UPSERT
        # =====================================

        client.upsert(
            collection_name=
            qdrant_collection,

            points=
            points
        )

        processed += len(
            batch_records
        )

        save_checkpoint(
            checkpoint_name,
            processed
        )

        print(
            f"{checkpoint_name}: "
            f"{processed}"
        )

    print(
        f"\nFinished "
        f"{checkpoint_name}"
    )


# =====================================
# LOAD DATA
# =====================================

print(
    "\nLoading Collection A..."
)

a_records = load_jsonl(
    COLLECTION_A,
    "A"
)

expanded_a = []

for record in a_records:

    expanded_a.extend(
        expand_record(
            record
        )
    )

print(
    f"A Expanded: "
    f"{len(expanded_a)}"
)

print(
    "\nLoading Collection B..."
)

b_records = load_jsonl(
    COLLECTION_B,
    "B"
)

print(
    "\nLoading Collection C..."
)

c_records = load_jsonl(
    COLLECTION_C,
    "C"
)

print(
    f"A: {len(expanded_a)}"
)

print(
    f"B: {len(b_records)}"
)

print(
    f"C: {len(c_records)}"
)

# =====================================
# RUN
# =====================================

'''ingest_collection(
    expanded_a,
    "statutes",
    "statutes"
)'''

ingest_collection(
    b_records,
    "explanations",
    "explanations"
)

'''ingest_collection(
    c_records,
    "judgments",
    "judgments"
)'''

client.close()

print(
    "\nALL DONE"
)