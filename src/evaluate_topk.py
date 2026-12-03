import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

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

top1_correct = 0
top3_correct = 0

for item in test_queries:

    query = item["query"]
    expected = item["expected"]

    q_emb = model.encode(
        [query],
        normalize_embeddings=True
    )

    q_emb = np.array(q_emb).astype("float32")

    scores, indices = index.search(q_emb, 3)

    top1_doc = documents[indices[0][0]]

    top3_docs = [
        documents[idx]
        for idx in indices[0]
    ]

    if expected in top1_doc:
        top1_correct += 1

    if any(expected in doc for doc in top3_docs):
        top3_correct += 1

top1_accuracy = (
    top1_correct / len(test_queries)
) * 100

top3_accuracy = (
    top3_correct / len(test_queries)
) * 100

print("\n=================")
print(f"Top-1 Accuracy: {top1_accuracy:.2f}%")
print(f"Top-3 Accuracy: {top3_accuracy:.2f}%")
print("=================")