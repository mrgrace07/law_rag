from retrieval.retrieval_manager import (
    retrieve_legal_context
)

from retrieval.answer_builder import (
    build_context
)

from llm.prompt_builder import (
    build_prompt
)

from llm.ollama_client import (
    ask_llm
)


def answer_question(
    client,
    question
):

    retrieved = retrieve_legal_context(
        client,
        question
    )

    context = build_context(
        retrieved
    )

    prompt = build_prompt(
        question,
        context
    )

    answer = ask_llm(
        prompt
    )

    return answer