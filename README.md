# Faithfulness-Grounded Cross-Lingual RAG for Code-Mixed Languages

A research-oriented Retrieval-Augmented Generation (RAG) system designed to investigate factual grounding, hallucination mitigation, and multilingual retrieval for low-resource and code-mixed language scenarios.

This project serves as a proof-of-concept implementation supporting future research in:

- Telugu-English (Tenglish) retrieval
- Hindi-English (Hinglish) retrieval
- Romanized Arabic (Arabizi) retrieval
- Faithfulness-aware answer generation
- Hallucination mitigation
- Trustworthy NLP systems

---

# Research Motivation

Large Language Models often generate fluent but factually unsupported answers when dealing with low-resource, multilingual, and code-mixed inputs.

This project investigates whether Retrieval-Augmented Generation (RAG) can improve factual grounding by retrieving evidence before response generation.

The long-term objective is to develop reliable multilingual AI systems that remain faithful to evidence even when processing queries written in mixed-language and Romanized formats.

---

# System Architecture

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
```

---

# Features

✅ Cross-Lingual Retrieval

✅ Telugu-English (Tenglish) Query Support

✅ Hindi-English (Hinglish) Query Support

✅ Romanized Arabic (Arabizi) Query Support

✅ FAISS Vector Database

✅ Multilingual BGE-M3 Embeddings

✅ Llama 3.2 Based Answer Generation

✅ Gradio Web Interface

✅ Retrieval Evaluation Framework

✅ Explainable RAG (Retrieved Context + Generated Answer)

✅ Hallucination Analysis

✅ Faithfulness-Oriented Design

---

# Supported Query Types

## English

```text
What is RAG?
What is FAISS?
What is prompt engineering?
```

## Telugu-English (Tenglish)

```text
Machine Learning ante enti?
MBZUAI students ki scholarship untunda?
Cross lingual retrieval ante enti?
```

## Hindi-English (Hinglish)

```text
Machine Learning kya hai?
RAG kya hai?
FAISS kya hai?
```

## Romanized Arabic (Arabizi)

```text
shu howa artificial intelligence?
keef machine translation works?
```

---

# Evaluation Results

| Metric | Score |
|----------|----------|
| Top-1 Accuracy | 75% |
| Top-3 Accuracy | 100% |

---

# Key Observations

- The retriever successfully identifies relevant English documents for Telugu-English (Tenglish) queries.
- The retriever successfully identifies relevant English documents for Hindi-English (Hinglish) queries.
- Prompt engineering improved response grounding and reduced hallucinated outputs.
- The framework successfully supports English, Tenglish, and Hinglish retrieval.
- Arabizi queries demonstrated concept recognition but weaker retrieval alignment.
- Faithfulness evaluation showed strong grounding between retrieved evidence and generated responses.

---

# Demo Screenshots

## Telugu-English (Tenglish) Query

![alt text](scholarship_demo.png-3.png)

**Query**

```text
MBZUAI students ki scholarship untunda?
```

**Result**

The system successfully retrieves relevant English knowledge and generates a grounded response for a Telugu-English code-mixed query.

---

## Hindi-English (Hinglish) Query

![alt text](hinglish_demo.png-2.png)

**Query**

```text
Machine Learning kya hai?
```

**Result**

The system successfully aligns Hindi-English code-mixed queries with English knowledge sources and generates grounded responses.

---

## Cross-Lingual Retrieval Query

![alt text](cross_lingual_demo.png-4.png)

**Query**

```text
What is cross lingual retrieval?
```

**Result**

The system retrieves relevant multilingual knowledge and generates evidence-grounded explanations.

---

## Arabizi Evaluation

### Example Query

```text
shu howa artificial intelligence?
```

### Observation

The system successfully identified the Artificial Intelligence concept but retrieved a less relevant supporting passage than expected.

### Research Finding

Retrieval alignment remained stronger for Telugu-English (Tenglish) and Hindi-English (Hinglish) queries than for Romanized Arabic (Arabizi) queries.

This observation highlights an important future research direction for low-resource multilingual retrieval systems.

### Status

⚠️ Partial Success

---

# Sample Output

### Query

```text
MBZUAI students ki scholarship untunda?
```

### Retrieved Context

```text
Students at MBZUAI receive full scholarships,
accommodation and health insurance.
```

### Generated Answer

```text
Students at MBZUAI receive full scholarships.
```

---

# Project Structure

```text
CL-RAG-CodeMixed-Hallucination
│
├── app
│   └── gradio_app.py
│
├── assets
│   ├── cross_lingual_demo.png.png
│   ├── hinglish_demo.png.png
│   ├── machine_learning_demo.png.png
│   └── scholarship_demo.png.png
│
├── data
│   ├── passages.json
│   ├── test_queries.json
│   ├── code_mixed_queries.json
│   ├── tenglish_fact_v1.json
│   ├── hinglish_fact_v1.json
│   ├── arabizi_fact_v1.json
│   └── .gitkeep
│
├── models
│
├── notebooks
│
├── paper
│   ├── abstract.md
│   ├── introduction.md
│   ├── literature_review.md
│   ├── methodology.md
│   ├── implementation.md
│   ├── results.md
│   ├── conclusion.md
│   └── final_research_summary.md
│
├── results
│   ├── arabizi_analysis.md
│   ├── evaluation_results.csv
│   ├── experiment_2.md
│   ├── faithfulness_results.csv
│   ├── hallucination_results.csv
│   ├── language_benchmark.md
│   └── research_notes.md
│
├── src
│   ├── retriever.py
│   ├── faiss_retriever.py
│   ├── rag_pipeline.py
│   ├── evaluate.py
│   ├── evaluate_topk.py
│   ├── evaluate_and_log.py
│   ├── faithfulness_score.py
│   ├── generate_queries.py
│   ├── multilingual_benchmark.py
│   └── multilingual_evaluate.py
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

# Technology Stack

- Python
- Sentence Transformers
- BGE-M3
- FAISS
- Ollama
- Llama 3.2
- Gradio
- NumPy

---

# Research Contribution

This work investigates:

- Cross-lingual information retrieval
- Telugu-English (Tenglish) code-mixed question answering
- Hindi-English (Hinglish) code-mixed question answering
- Romanized Arabic (Arabizi) retrieval
- Retrieval-Augmented Generation (RAG)
- Hallucination mitigation through grounded retrieval
- Faithfulness-aware response generation
- Explainable AI systems
- Trustworthy multilingual NLP

---

# Future Work

- Expand benchmark to 100+ passages
- Expand evaluation to 100+ multilingual queries
- Implement automated faithfulness scoring
- Add hallucination detection metrics
- Evaluate on larger multilingual datasets
- Fine-tune multilingual retrieval models
- Deploy using Hugging Face Spaces
- Improve Arabizi retrieval alignment

---

# Author

**Jasmin**

AI & NLP Research Enthusiast

### Research Interests

- Trustworthy NLP
- Multilingual AI
- Hallucination Mitigation
- Retrieval-Augmented Generation
- Cross-Lingual Representation Learning
