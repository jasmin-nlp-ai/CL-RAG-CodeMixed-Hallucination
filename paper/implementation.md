Implementation
Development Environment
The proposed Cross-Lingual Retrieval-Augmented Generation framework was implemented using Python and developed in Visual Studio Code on a Windows environment.

Software Components
Python
BGE-M3 Embedding Model
FAISS Vector Database
Ollama
Llama 3.2
Gradio
NumPy
Sentence Transformers
Knowledge Base Construction
A custom multilingual knowledge base was created using JSON documents.

The knowledge base contains factual information related to:

Artificial Intelligence
Machine Learning
Retrieval-Augmented Generation
FAISS
Prompt Engineering
Hallucination Mitigation
Natural Language Processing
Cross-Lingual Retrieval
The documents are stored in:

data/passages.json
Cross-Lingual Dataset Construction
Three multilingual benchmark datasets were developed:

Tenglish Dataset
data/tenglish_fact_v1.json
Supports Telugu-English code-mixed queries.

Hinglish Dataset
data/hinglish_fact_v1.json
Supports Hindi-English code-mixed queries.

Arabizi Dataset
data/arabizi_fact_v1.json
Supports Romanized Arabic queries.

Retrieval Pipeline
The retrieval pipeline uses BGE-M3 multilingual embeddings.

Each document in the knowledge base is converted into dense vector representations and stored using FAISS.

Workflow:

Query
↓
BGE-M3 Embedding
↓
FAISS Similarity Search
↓
Top-K Retrieval
Response Generation
Retrieved documents are combined into a context block and passed to Llama 3.2 through Ollama.

Prompt engineering was used to encourage grounded answers and reduce hallucinations.

Workflow:

Retrieved Context
↓
Llama 3.2
↓
Generated Answer
Faithfulness Evaluation
A custom faithfulness scoring module was implemented.

The module compares:

Retrieved Context
and
Generated Answer
to calculate:

Faithfulness Score
Outputs include:

Grounded
Potential Hallucination
User Interface
A Gradio-based web application was developed.

Features include:

Query Input
Retrieved Context Display
Generated Answer Display
Cross-Lingual Query Support
The application supports:

✅ English

✅ Telugu-English (Tenglish)

✅ Hindi-English (Hinglish)

✅ Romanized Arabic (Arabizi)

Project Repository
The complete implementation, evaluation scripts, datasets, screenshots, and documentation are available through the project's GitHub repository.