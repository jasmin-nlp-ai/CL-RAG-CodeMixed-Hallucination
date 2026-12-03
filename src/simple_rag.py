import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading BGE-M3...")

model = SentenceTransformer("BAAI/bge-m3")

with open("data/passages.json", "r", encoding="utf-8") as f:
    passages = json.load(f)

documents = [p["text"] for p in passages]

embeddings = model.encode(
    documents,
    normalize_embeddings=True
)

embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatIP(embeddings.shape[1])

index.add(embeddings)

query = input("Question: ")

query_embedding = model.encode(
    [query],
    normalize_embeddings=True
)

query_embedding = np.array(query_embedding).astype("float32")

scores, indices = index.search(query_embedding, 3)

print("\nRetrieved Context:\n")

for idx in indices[0]:
    print("-", documents[idx])