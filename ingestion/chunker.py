import uuid


def chunk_text(
    text,
    chunk_size=1200,
    overlap=200
):
    """
    Sliding window chunking.
    """

    if len(text) <= chunk_size:
        return [text]

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += (
            chunk_size - overlap
        )

    return chunks


def expand_record(
    record,
    chunk_size=1200,
    overlap=200
):
    """
    Convert one record into
    one or more chunked records.
    """

    text_chunks = chunk_text(
        record["text"],
        chunk_size,
        overlap
    )

    expanded = []

    for idx, chunk in enumerate(
        text_chunks
    ):

        new_record = {

            "collection":
            record["collection"],

            "chunk_id":
            f"{record['chunk_id']}_chunk_{idx}",

            "parent_id":
            record["chunk_id"],

            "chunk_index":
            idx,

            "text":
            chunk,

            "metadata":
            record["metadata"]

        }

        expanded.append(
            new_record
        )

    return expanded


if __name__ == "__main__":

    sample = (
        "A" * 5000
    )

    chunks = chunk_text(
        sample
    )

    print(
        f"Chunks: {len(chunks)}"
    )

    print(
        f"First Length: {len(chunks[0])}"
    )