def build_prompt(
    question,
    context
):

    return f"""
You are a legal research assistant.

Answer only from the supplied legal context.

If the answer cannot be determined,
say so.

Question:
{question}

Legal Context:
{context}

Answer:
"""