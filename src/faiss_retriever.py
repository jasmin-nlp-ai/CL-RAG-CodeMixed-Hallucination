import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading BGE-M3 model...")

model = SentenceTransformer("BAAI/bge-m3")

with open("data/passages.json", "r", encoding="utf-8") as f:
    passages = json.load(f)

documents = [item["text"] for item in passages]

print("Creating embeddings...")

embeddings = model.encode(
    documents,
    normalize_embeddings=True
)

embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

print(f"Indexed {len(documents)} documents")

while True:

    query = input("\nEnter query (or type exit): ")

    if query.lower() == "exit":
        break

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    query_embedding = np.array(query_embedding).astype("float32")

    scores, indices = index.search(query_embedding, 3)

    print("\nTop Results:")

    for rank, idx in enumerate(indices[0]):
        print(f"\nRank {rank+1}")
        print(documents[idx])
        print(f"Score: {scores[0][rank]:.4f}")