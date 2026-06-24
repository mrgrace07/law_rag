def build_context(context):

    sections = []

    # ==========================
    # STATUTES
    # ==========================

    if context["statutes"]:

        sections.append(
            "STATUTE\n"
            "========\n"
        )

        for item in context["statutes"]:

            sections.append(
                item["text"]
            )

            sections.append("\n")

    # ==========================
    # EXPLANATIONS
    # ==========================

    if context["explanations"]:

        sections.append(
            "\nCOMMENTARY\n"
            "==========\n"
        )

        for item in context["explanations"]:

            sections.append(
                item["text"][:1000]
            )

            sections.append("\n")

    # ==========================
    # JUDGMENTS
    # ==========================

    if context["judgments"]:

        sections.append(
            "\nPRECEDENTS\n"
            "==========\n"
        )

        for item in context["judgments"][:3]:

            sections.append(
                item["text"][:1000]
            )

            sections.append("\n")

    return "\n".join(
        sections
    )