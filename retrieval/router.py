from qdrant_client import QdrantClient

from ingestion.embedder import embed_texts

from retrieval.fusion import fuse_results
from retrieval.query_parser import parse_query
from retrieval.direct_lookup import find_section

# ==================================================
# QDRANT
# ==================================================

client = QdrantClient(
    path="./qdrant_data"
)

# ==================================================
# SEARCH FUNCTION
# ==================================================

def search_collection(
    collection_name,
    query_vector,
    limit=5
):

    return client.query_points(
        collection_name=collection_name,
        query=query_vector,
        limit=limit
    ).points


# ==================================================
# DIRECT LOOKUP PRINT
# ==================================================

def print_direct_hits(hits):

    print("\nDIRECT LOOKUP MODE")
    print("=" * 80)

    for hit in hits:

        payload = hit.payload

        print()

        print(
            payload["chunk_id"]
        )

        print()

        print(
            payload["text"]
        )

        print(
            "\n" + "-" * 80
        )


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    query = "What is Section 302 IPC?"

    parsed = parse_query(
        query
    )

    print(
        "\nPARSED QUERY:"
    )

    print(
        parsed
    )

    # ==========================================
    # DIRECT LOOKUP PATH
    # ==========================================

    if parsed["section"]:

        hits = find_section(
            client,
            parsed["section"],

            parsed["act"]
        )

        if hits:

            print_direct_hits(
                hits
            )

            client.close()

            exit()

    # ==========================================
    # VECTOR SEARCH PATH
    # ==========================================

    print(
        "\nEmbedding query...\n"
    )

    query_vector = embed_texts(
        [query]
    )[0]

    statutes = search_collection(
        "statutes",
        query_vector,
        limit=5
    )

    explanations = search_collection(
        "explanations",
        query_vector,
        limit=5
    )

    judgments = search_collection(
        "judgments",
        query_vector,
        limit=5
    )

    fused = fuse_results(
        statutes,
        explanations,
        judgments
    )

    print("\nTOP FUSED RESULTS")
    print("=" * 80)

    for hit in fused[:10]:

        print(
            f"\nSource : {hit['source']}"
        )

        print(
            f"Score  : {round(hit['score'],4)}"
        )

        print(
            f"Chunk  : {hit['chunk_id']}"
        )

        print("\nText:")

        print(
            hit["text"][:500]
        )

        print(
            "\n" + "-" * 80
        )

    client.close()