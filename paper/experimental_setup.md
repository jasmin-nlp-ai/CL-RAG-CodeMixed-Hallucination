# 4. Experimental Setup

## 4.1 Knowledge Base

The experiments were conducted using a custom factual knowledge base consisting of 40 English-language passages stored in JSON format. The passages cover topics related to:

- Artificial Intelligence
- Machine Learning
- Retrieval-Augmented Generation (RAG)
- FAISS
- Prompt Engineering
- Hallucination Mitigation
- Multilingual NLP
- Cross-Lingual Retrieval
- MBZUAI Research Topics

Each passage was intentionally designed as a concise factual statement to facilitate retrieval and evaluation.

## 4.2 Query Categories

The framework was evaluated using multilingual and code-mixed queries spanning four language styles:

- English
- Telugu-English (Tenglish)
- Hindi-English (Hinglish)
- Romanized Arabic (Arabizi)

These query styles were selected because they represent real-world multilingual communication patterns frequently observed in social media, messaging platforms, and online search behavior.

## 4.3 Retrieval Configuration

The retrieval pipeline utilized the BGE-M3 multilingual embedding model for dense semantic representation.

Document embeddings were indexed using FAISS for efficient similarity search.

For each query:

1. The query was converted into a dense vector representation using BGE-M3.
2. FAISS retrieved the most relevant documents based on vector similarity.
3. The top-k retrieved passages were selected as supporting evidence.
4. Retrieved passages were forwarded to the generation module.

## 4.4 Generation Configuration

The generation component used Llama 3.2 executed locally through Ollama.

Retrieved evidence was incorporated into a structured prompt that instructed the model to:

- Use only retrieved information whenever possible.
- Avoid unsupported statements.
- Generate concise factual responses.
- Remain faithful to retrieved evidence.

This retrieval-grounded prompting strategy was intended to reduce hallucinated outputs.

## 4.5 Evaluation Metrics

The system was evaluated using the following metrics:

### Top-1 Retrieval Accuracy

Measures whether the correct supporting document was ranked first among retrieved documents.

### Top-3 Retrieval Accuracy

Measures whether the correct supporting document appeared within the top three retrieved documents.

### Faithfulness Score

Measures the degree to which generated responses are supported by retrieved evidence.

### Hallucination Status

Classifies generated outputs as:

- Grounded
- Potential Hallucination

## 4.6 Experimental Environment

| Component | Configuration |
|------------|---------------|
| Programming Language | Python |
| Embedding Model | BAAI/BGE-M3 |
| Vector Search Engine | FAISS |
| Language Model | Llama 3.2 |
| Local Runtime | Ollama |
| User Interface | Gradio |
| Development Environment | Visual Studio Code |
| Operating System | Windows |

## 4.7 LoRA Exploration Setup

A supplementary parameter-efficient fine-tuning experiment was conducted using LoRA and PEFT techniques.

The experimental setup consisted of:

| Component | Configuration |
|------------|---------------|
| Base Model | TinyLlama-1.1B-Chat |
| Framework | PEFT |
| Adaptation Method | LoRA |
| Dataset Size | 120 multilingual instruction examples |
| Hardware | Tesla T4 GPU |
| LoRA Rank (r) | 16 |
| Alpha | 32 |
| Dropout | 0.05 |

The objective of this experiment was to investigate the feasibility of multilingual adaptation using parameter-efficient methods rather than establish definitive performance improvements.