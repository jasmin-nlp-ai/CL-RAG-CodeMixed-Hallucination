import json
import faiss
import numpy as np
import ollama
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

context = "\n".join(
    [documents[idx] for idx in indices[0]]
)

#print("\n====================")
#print("RETRIEVED CONTEXT")
#print("====================")
#print(context)

prompt = f"""
You are a helpful AI assistant.

Your task is to answer the user's question using ONLY the information provided in the retrieved context.

Retrieved Context:
{context}

Question:
{query}

Instructions:
- Use only the retrieved context.
- Answer directly if the answer is present.
- Do not refuse.
- Do not say "I can't help with that".
- Do not say that the context is insufficient unless the answer is genuinely missing.
- If scholarships are mentioned, explicitly mention scholarships.
- If PhD programs are mentioned, explicitly mention the PhD programs.
- Respond in complete sentences.
- Keep the answer concise and factual.

Answer:
"""

#print("\n====================")
#print("PROMPT SENT TO MODEL")
#print("====================")
#print(prompt)

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "system",
            "content": "You answer questions strictly from the provided context."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\nANSWER:\n")
print(response["message"]["content"])