import gradio as gr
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


def answer_question(query):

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

    context = "\n".join(
        [documents[idx] for idx in indices[0]]
    )

    prompt = f"""
You are a question answering system.

Use ONLY the retrieved context.

Retrieved Context:
{context}

Question:
{query}

Rules:
- Do not invent information.
- Do not add information.
- Only use facts explicitly stated in the context.
- If scholarships are mentioned, answer exactly what the context says.
- If the answer is not present, say:
"The answer is not available in the retrieved context."

Answer:
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return f"""
Retrieved Context:

{context}

--------------------------------

Generated Answer:

{response['message']['content']}
"""


demo = gr.Interface(
    fn=answer_question,
    inputs=gr.Textbox(label="Ask a Question"),
    outputs=gr.Textbox(label="Answer"),
    title="Cross-Lingual RAG Demo",
    description="BGE-M3 + FAISS + Llama 3.2"
)

demo.launch()