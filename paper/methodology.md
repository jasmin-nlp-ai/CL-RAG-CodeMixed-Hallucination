# 3. Methodology

## 3.1 Overview

This work proposes a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation (RAG) framework for multilingual and code-mixed question answering. The framework is designed to support English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) queries while maintaining factual grounding through retrieval-based response generation.

The system combines multilingual embeddings, dense vector retrieval, large language model generation, faithfulness evaluation, and hallucination analysis within a unified pipeline.

## 3.2 System Architecture

The overall architecture of the proposed framework is shown below.

```text
User Query
      │
      ▼
BGE-M3 Embedding Model
      │
      ▼
FAISS Vector Search
      │
      ▼
Top-K Retrieved Context
      │
      ▼
Llama 3.2 (Ollama)
      │
      ▼
Generated Answer
      │
      ▼
Faithfulness Evaluation
      │
      ▼
Hallucination Analysis
      │
      ▼
Final Response
```

The framework first retrieves semantically relevant knowledge from a document collection and then generates responses using the retrieved evidence. A post-generation evaluation stage measures faithfulness and identifies potential hallucinations.

## 3.3 Knowledge Base Construction

A custom knowledge base was constructed using factual passages stored in JSON format (`passages.json`).

The knowledge base contains information covering:

- Artificial Intelligence
- Machine Learning
- Retrieval-Augmented Generation (RAG)
- FAISS
- Prompt Engineering
- Hallucination Mitigation
- Multilingual NLP
- MBZUAI Research Topics

Each knowledge entry is represented as a concise factual passage to facilitate retrieval and evaluation.

## 3.4 Cross-Lingual Retrieval

To support multilingual and code-mixed queries, the framework employs the BGE-M3 multilingual embedding model.

Both user queries and knowledge-base documents are converted into dense vector representations within a shared semantic space. This enables semantically similar texts from different languages and language variants to be mapped close together.

Example queries include:

```text
Machine Learning ante enti?
Machine Learning kya hai?
shu howa artificial intelligence?
```

Through multilingual embeddings, these queries can retrieve relevant English-language passages without requiring explicit translation.

## 3.5 Vector Search Using FAISS

Dense document embeddings are indexed using Facebook AI Similarity Search (FAISS).

For each incoming query, FAISS performs nearest-neighbor retrieval and returns the top-k most relevant passages based on vector similarity.

Advantages of FAISS include:

- Fast retrieval
- Semantic matching
- Scalable vector search
- Language-independent retrieval

## 3.6 Response Generation

After retrieval, the top-ranked passages are combined into a retrieval context.

The context is supplied to Llama 3.2 running locally via Ollama. Prompt engineering techniques are used to encourage grounded generation and reduce the likelihood of unsupported responses.

The model is instructed to generate answers using only the retrieved evidence whenever possible.

## 3.7 Supported Language Styles

The framework evaluates retrieval performance across four language categories:

### English

```text
What is RAG?
```

### Telugu-English (Tenglish)

```text
Machine Learning ante enti?
```

### Hindi-English (Hinglish)

```text
Machine Learning kya hai?
```

### Romanized Arabic (Arabizi)

```text
shu howa artificial intelligence?
```

These language styles were selected to represent code-mixed and transliterated query formats commonly encountered in real-world multilingual communication.

## 3.8 Faithfulness Evaluation

A custom faithfulness evaluation module is used to assess the relationship between generated responses and retrieved evidence.

Faithfulness is estimated by measuring lexical overlap between:

- Retrieved Context
- Generated Answer

Example output:

```text
Faithfulness Score: 100%
Status: Grounded
```

This evaluation provides a simple mechanism for identifying potentially unsupported generations.

## 3.9 Hallucination Analysis

Hallucination analysis is performed to identify situations where generated responses are not adequately supported by retrieved evidence.

The analysis focuses on:

- Successful retrieval with grounded generation
- Successful retrieval with unsupported generation
- Retrieval failures
- Generation failures

Special attention is given to multilingual and code-mixed queries where semantic alignment may be more challenging.

## 3.10 Evaluation Metrics

The following evaluation metrics are used:

### Top-1 Retrieval Accuracy

Measures whether the correct document is ranked as the first retrieved result.

### Top-3 Retrieval Accuracy

Measures whether the correct document appears within the top three retrieved documents.

### Faithfulness Score

Measures the degree of alignment between generated responses and retrieved evidence.

### Hallucination Status

Classifies outputs into two categories:

- Grounded
- Potential Hallucination

## 3.11 Experimental Environment

### Programming Language

- Python

### Embedding Model

- BAAI/BGE-M3

### Vector Database

- FAISS

### Large Language Model

- Llama 3.2 (Ollama)

### User Interface

- Gradio

### Development Environment

- Visual Studio Code
- Windows