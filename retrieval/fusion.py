def fuse_results(
    statutes,
    explanations,
    judgments
):

    merged = []

    for hit in statutes:

        merged.append({

            "source":
            "statute",

            "score":
            hit.score,

            "chunk_id":
            hit.payload["chunk_id"],

            "text":
            hit.payload["text"],

            "metadata":
            hit.payload.get(
                "metadata", {}
            )
        })

    for hit in explanations:

        merged.append({

            "source":
            "explanation",

            "score":
            hit.score,

            "chunk_id":
            hit.payload["chunk_id"],

            "text":
            hit.payload["text"],

            "metadata":
            hit.payload.get(
                "metadata", {}
            )
        })

    for hit in judgments:

        merged.append({

            "source":
            "judgment",

            "score":
            hit.score,

            "chunk_id":
            hit.payload["chunk_id"],

            "text":
            hit.payload["text"],

            "metadata":
            hit.payload.get(
                "metadata", {}
            )
        })

    merged.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return merged