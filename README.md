# Faithfulness-Grounded Cross-Lingual RAG and Parameter-Efficient Fine-Tuning for Code-Mixed Languages

A research-oriented Cross-Lingual Retrieval-Augmented Generation (RAG) and Parameter-Efficient Fine-Tuning framework designed to investigate factual grounding, hallucination mitigation, multilingual retrieval, and scalable adaptation for low-resource and code-mixed language scenarios.

This project serves as a proof-of-concept implementation supporting future research in:

- Telugu-English (Tenglish) retrieval
- Hindi-English (Hinglish) retrieval
- Romanized Arabic (Arabizi) retrieval
- Faithfulness-aware answer generation
- Hallucination mitigation
- Trustworthy NLP systems


## Research Paper

📄 [View Full Paper](paper/final_paper.pdf)
---

## Citation

DOI: https://doi.org/10.5281/zenodo.25087909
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
BGE-M3 Multilingual Embedding Model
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

---

# LoRA / QLoRA Adaptation Workflow

```text
Multilingual Instruction Dataset
      │
      ▼
TinyLlama-1.1B
      │
      ▼
LoRA Adapter Configuration
      │
      ▼
Parameter-Efficient Fine-Tuning
      │
      ▼
Multilingual Adaptation Experiment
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

✅ Faithfulness Evaluation

✅ Hallucination Analysis

✅ Unsupported Query Detection

✅ Multilingual Benchmarking

✅ LoRA / QLoRA-Based Parameter-Efficient Fine-Tuning Exploration

✅ Multilingual Instruction Dataset Construction (120 Examples)

✅ GPU-Based Fine-Tuning Environment (Tesla T4)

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

Evaluation was conducted on a multilingual factual query benchmark covering English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) query variants.


| Metric | Score |
|----------|-----------|
| Top-1 Retrieval Accuracy | 75% |
| Top-3 Retrieval Accuracy | 100% |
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

![Scholarship Demo](assets/scholarship_demo.png)

**Query**

```text
MBZUAI students ki scholarship untunda?
```

**Result**

The system successfully retrieves relevant English knowledge and generates a grounded response for a Telugu-English code-mixed query.

---

## Hindi-English (Hinglish) Query

![Hinglish Demo](assets/hinglish_demo.png)

**Query**

```text
Machine Learning kya hai?
```

**Result**

The system successfully aligns Hindi-English code-mixed queries with English knowledge sources and generates grounded responses.

---

## Cross-Lingual Retrieval Query

![Cross-Lingual Demo](assets/cross_lingual_demo.png)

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


### Key Research Finding

Retrieval performance remained strongest for Telugu-English (Tenglish) and Hindi-English (Hinglish) queries, while Romanized Arabic (Arabizi) queries exhibited lower retrieval alignment. This highlights a promising research direction for low-resource multilingual retrieval systems.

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
│   ├── cross_lingual_demo.png
│   ├── hinglish_demo.png
│   ├── machine_learning_demo.png
│   └── scholarship_demo.png
│
├── data
│   ├── passages.json
│   ├── test_queries.json
│   ├── code_mixed_queries.json
│   ├── tenglish_fact_v1.json
│   ├── hinglish_fact_v1.json
│   ├── arabizi_fact_v1.json
│   └── qlora_train.json
│
|
├── paper
│   ├── abstract.md
│   ├── introduction.md
│   ├── related_work.md
│   ├── methodology.md
│   ├── implementation.md
│   ├── experimental_setup.md
│   ├── results.md
│   ├── limitations.md
│   ├── references.md
│   ├── final_paper.md
│   └── final_paper.pdf
|
├── results
│   ├── arabizi_analysis.md
│   ├── evaluation_results.csv
│   ├── experiment_2.md
│   ├── faithfulness_results.csv
│   ├── hallucination_results.csv
│   ├── language_benchmark.md
│   ├── research_notes.md
│   └── qlora_experiment.md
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
│   ├── multilingual_evaluate.py
│   ├── build_qlora_dataset.py
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## Technology Stack

### Core NLP & Retrieval

- Python
- Sentence Transformers
- BAAI/BGE-M3
- FAISS
- NumPy

### Language Models

- Llama 3.2 (Ollama)
- TinyLlama-1.1B-Chat

### Fine-Tuning & Adaptation

- PEFT (Parameter-Efficient Fine-Tuning)
- LoRA (Low-Rank Adaptation)
- QLoRA Workflow Exploration
- Hugging Face Transformers
- TRL (Transformer Reinforcement Learning Library)

### User Interface

- Gradio

### Development & Experimentation

- Visual Studio Code
- Kaggle Notebooks
- Tesla T4 GPU

---


# Research Contributions

1. Constructed a multilingual factual retrieval benchmark covering English, Tenglish, Hinglish, and Arabizi query styles.

2. Developed a cross-lingual Retrieval-Augmented Generation framework using BGE-M3 embeddings and FAISS retrieval.

3. Investigated retrieval faithfulness and hallucination mitigation in multilingual and code-mixed settings.

4. Performed qualitative error analysis to identify retrieval challenges in Romanized Arabic (Arabizi) queries.

5. Explored parameter-efficient multilingual adaptation through LoRA/PEFT workflows on TinyLlama-1.1B.
---

# LoRA / QLoRA Exploration

As an extension of the core Cross-Lingual RAG framework, a parameter-efficient fine-tuning workflow was explored using LoRA adapters, PEFT, TinyLlama-1.1B, and Tesla T4 GPUs.

## QLoRA Experiment Setup

- Model: TinyLlama-1.1B-Chat
- Framework: PEFT
- Hardware: Tesla T4 GPU
- Dataset Size: 120 multilingual examples

### Languages

- English
- Telugu-English (Tenglish)
- Hindi-English (Hinglish)
- Romanized Arabic (Arabizi)

## LoRA Configuration

- Rank (r): 16
- Alpha: 32
- Dropout: 0.05

### Target Modules

- q_proj
- v_proj

## Adapter Statistics

| Metric | Value |
|----------|-----------|
| Trainable Parameters | 2,252,800 |
| Total Parameters | 1,102,301,184 |
| Trainable Percentage | 0.2044% |

## Outcomes

- Successfully configured a parameter-efficient fine-tuning workflow using LoRA adapters
- Built a multilingual instruction dataset for adaptation experiments
- Validated GPU-based adapter training on Tesla T4 hardware
- Explored multilingual adaptation for English, Tenglish, Hinglish, and Arabizi query styles

## Research Note

This work includes an exploratory PEFT/LoRA adaptation study using TinyLlama-1.1B and a small multilingual instruction dataset (120 examples). The objective was to investigate the feasibility of parameter-efficient multilingual adaptation rather than establish definitive performance gains. Larger-scale experiments remain future work.
---

# Future Work

- Expand benchmark to 1000+ passages
- Expand evaluation to 1000+ multilingual queries
- Automated faithfulness scoring
- Hallucination detection metrics
- Larger multilingual alignment experiments
- Full-scale LoRA / QLoRA training and evaluation
- Fine-tune multilingual retrieval models
- Deploy using Hugging Face Spaces
- Improve Arabizi retrieval alignment

---

# Author

**Thaminah Jasmin Sheik**

Master of Computer Applications (MCA), Andhra University

GitHub: https://github.com/jasmin-nlp-ai

### Research Interests

- Trustworthy NLP
- Multilingual AI
- Hallucination Mitigation
- Retrieval-Augmented Generation
- Cross-Lingual Representation Learning
- Parameter-Efficient Fine-Tuning