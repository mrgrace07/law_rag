from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from retrieval.act_mapper import ACT_MAP


def find_section(
    client,
    section_number,
    act=None,
    limit=5
):

    conditions = [

        FieldCondition(
            key="metadata.section_number",
            match=MatchValue(
                value=section_number
            )
        )
    ]

    if act:

        mapped_act = ACT_MAP.get(
            act
        )

        if mapped_act:

            conditions.append(

                FieldCondition(
                    key="metadata.act_short",
                    match=MatchValue(
                        value=mapped_act
                    )
                )
            )

    hits, _ = client.scroll(

        collection_name="statutes",

        scroll_filter=Filter(
            must=conditions
        ),

        limit=limit
    )

    return hits