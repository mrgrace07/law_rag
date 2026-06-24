from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-base-en-v1.5"

print("Loading embedding model...")

model = SentenceTransformer(
    MODEL_NAME
)

print("Model loaded")


def embed_texts(texts):

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=False,
        normalize_embeddings=True
    )

    return embeddings
if __name__ == "__main__":

    sample = [
        "Punishment for murder",
        "Cheating and dishonestly inducing delivery of property"
    ]

    vectors = embed_texts(
        sample
    )

    print(
        len(vectors)
    )

    print(
        len(vectors[0])
    )