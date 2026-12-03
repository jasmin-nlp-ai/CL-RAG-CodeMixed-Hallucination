import csv
import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("BAAI/bge-m3")

with open("data/passages.json", "r", encoding="utf-8") as f:
    passages = json.load(f)

with open("data/test_queries.json", "r", encoding="utf-8") as f:
    queries = json.load(f)

documents = [p["text"] for p in passages]

embeddings = model.encode(
    documents,
    normalize_embeddings=True
)

embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

results = []

for q in queries:

    query = q["query"]
    expected = q["expected"]

    q_emb = model.encode(
        [query],
        normalize_embeddings=True
    )

    q_emb = np.array(q_emb).astype("float32")

    scores, indices = index.search(q_emb, 3)

    retrieved = [
        documents[idx]
        for idx in indices[0]
    ]

    correct = any(
        expected in doc
        for doc in retrieved
    )

    results.append(
        [query, correct]
    )

with open(
    "results/evaluation_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.writer(f)

    writer.writerow(
        ["Query", "Correct"]
    )

    writer.writerows(results)

print("Results saved successfully.")