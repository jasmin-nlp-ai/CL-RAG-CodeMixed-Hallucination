import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading BGE-M3...")

model = SentenceTransformer("BAAI/bge-m3")

with open("data/passages.json", "r", encoding="utf-8") as f:
    passages = json.load(f)

with open("data/test_queries.json", "r", encoding="utf-8") as f:
    test_queries = json.load(f)

documents = [p["text"] for p in passages]

embeddings = model.encode(
    documents,
    normalize_embeddings=True
)

embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatIP(embeddings.shape[1])

index.add(embeddings)

correct = 0

for item in test_queries:

    query = item["query"]
    expected = item["expected"]

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )

    query_embedding = np.array(
        query_embedding
    ).astype("float32")

    scores, indices = index.search(
        query_embedding,
        3
    )

    retrieved_docs = [
        documents[idx]
        for idx in indices[0]
    ]

    match = any(
        expected in doc
        for doc in retrieved_docs
    )

    if match:
        correct += 1

    print("\n-------------------")
    print("Query:", query)
    print("Correct:", match)

accuracy = (
    correct / len(test_queries)
) * 100

print("\n===================")
print("Top-3 Retrieval Accuracy")
print(f"{accuracy:.2f}%")
print("===================")