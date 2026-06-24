from qdrant_client import QdrantClient

client = QdrantClient(path="./qdrant_data")

print("Qdrant Embedded Started")

client.close()