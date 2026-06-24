from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchText
)


def find_related_explanations(
    client,
    section_number,
    act=None,
    limit=5
):

    conditions = [

        FieldCondition(
            key="metadata.related_sections",
            match=MatchText(
                text=section_number
            )
        )
    ]

    if act:

        conditions.append(

            FieldCondition(
                key="metadata.related_acts",
                match=MatchText(
                    text=act
                )
            )
        )

    hits, _ = client.scroll(

        collection_name="explanations",

        scroll_filter=Filter(
            must=conditions
        ),

        limit=limit
    )

    return hits


def find_related_judgments(
    client,
    section_number,
    limit=5
):

    hits, _ = client.scroll(

        collection_name="judgments",

        scroll_filter=Filter(

            must=[

                FieldCondition(

                    key="metadata.sections_cited",

                    match=MatchText(
                        text=section_number
                    )
                )

            ]
        ),

        limit=limit
    )

    return hits