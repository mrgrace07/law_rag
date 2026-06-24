from retrieval.query_parser import parse_query
from retrieval.direct_lookup import find_section

from retrieval.metadata_expander import (
    find_related_explanations,
    find_related_judgments
)


def retrieve_legal_context(
    client,
    query
):

    parsed = parse_query(
        query
    )

    result = {

        "query": query,

        "parsed": parsed,

        "statutes": [],

        "explanations": [],

        "judgments": []

    }

    if parsed["section"]:

        statutes = find_section(

            client,

            parsed["section"],

            parsed["act"]
        )

        result["statutes"] = [
            format_hit(h)
            for h in statutes
        ]

        explanations = (
            find_related_explanations(

                client,

                parsed["section"],  parsed["act"]
            )
        )

        result["explanations"] = [
            format_hit(h)
            for h in explanations
        ]

        judgments = (
            find_related_judgments(

                client,

                parsed["section"]
            )
        )

        result["judgments"] = [
            format_hit(h)
            for h in judgments
        ]

    return result

def format_hit(hit):

    return {

        "chunk_id":
        hit.payload["chunk_id"],

        "text":
        hit.payload["text"],

        "metadata":
        hit.payload["metadata"]

    }