# check_qdrant.py

from qdrant_client import QdrantClient

client = QdrantClient(
    path="./qdrant_data"
)

for c in client.get_collections().collections:
    print(c.name)

client.close()