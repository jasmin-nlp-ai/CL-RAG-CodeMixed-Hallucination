Cross-Lingual RAG for Telugu-English Code-Mixed Queries
A Retrieval-Augmented Generation (RAG) system designed to answer Telugu-English code-mixed questions using multilingual retrieval and grounded response generation.

Project Overview
This project investigates how Retrieval-Augmented Generation (RAG) can improve factual accuracy for Telugu-English code-mixed queries.

The system combines:

BGE-M3 multilingual embeddings
FAISS vector search
Llama 3.2 via Ollama
Gradio web interface
The goal is to retrieve relevant English knowledge and generate grounded responses for multilingual and code-mixed user queries.

System Architecture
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
Llama 3.2
    │
    ▼
Generated Answer
Features
✅ Cross-Lingual Retrieval
✅ Telugu-English Code-Mixed Query Support
✅ FAISS Vector Database
✅ Multilingual BGE-M3 Embeddings
✅ Llama 3.2 Based Answer Generation
✅ Gradio Web Interface
✅ Retrieval Evaluation Framework
✅ Explainable RAG (Retrieved Context + Generated Answer)
Example Queries
English Queries
What is RAG?
What is FAISS?
What is prompt engineering?
Telugu-English Code-Mixed Queries
MBZUAI students ki scholarship untunda?
Machine Learning ante enti?
Cross lingual retrieval ante enti?
Evaluation Results
Metric	Score
Top-1 Accuracy	75%
Top-3 Accuracy	100%
Key Observation
The retriever successfully identifies relevant English documents for Telugu-English code-mixed queries.

Prompt engineering improved response grounding and reduced hallucinated outputs.

Demo Screenshots
Machine Learning Query
![alt text](machine_learning_demo.png.png)

The system successfully retrieves relevant context and generates a grounded answer for a Telugu-English code-mixed query.

Scholarship Query
![alt text](scholarship_demo.png.png)

The system retrieves scholarship-related information and produces evidence-based responses.

Cross-Lingual Retrieval Query
![alt text](cross_lingual_demo.png-1.png)

The system demonstrates multilingual retrieval and grounded answer generation.

Sample Output
Query
MBZUAI students ki scholarship untunda?
Retrieved Context
Students at MBZUAI receive full scholarships, accommodation and health insurance.
Generated Answer
Students at MBZUAI receive full scholarships.
Project Structure
CL-RAG-CodeMixed-Hallucination
│
├── app
│   └── gradio_app.py
│
├── assets
│   ├── machine_learning_demo.png
│   ├── scholarship_demo.png
│   └── cross_lingual_demo.png
│
├── data
│   ├── passages.json
│   ├── test_queries.json
│   └── code_mixed_queries.json
│
├── results
│   ├── evaluation_results.csv
│   ├── experiment_2.md
│   └── research_notes.md
│
├── src
│   ├── retriever.py
│   ├── faiss_retriever.py
│   ├── rag_pipeline.py
│   ├── evaluate.py
│   ├── evaluate_topk.py
│   └── evaluate_and_log.py
│
└── README.md
Technology Stack
Python
Sentence Transformers
BGE-M3
FAISS
Ollama
Llama 3.2
Gradio
NumPy
Research Contribution
This work investigates:

Cross-lingual information retrieval
Telugu-English code-mixed question answering
Retrieval-Augmented Generation (RAG)
Hallucination mitigation through grounded retrieval
Explainable AI systems
Future Improvements
Increase dataset size to 100+ passages
Expand benchmark to 100+ queries
Improve cross-lingual answer generation
Deploy using Hugging Face Spaces
Evaluate with advanced retrieval metrics
Fine-tune domain-specific multilingual models
Author
Jasmin

AI & NLP Research Enthusiast

Target: MBZUAI PhD (Natural Language Processing)