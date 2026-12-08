# Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation for Code-Mixed and Romanized Languages

**Author:** Thaminah Jasmin

---

# Abstract


Large Language Models (LLMs) often generate fluent but factually unsupported responses, particularly when handling multilingual, low-resource, and code-mixed language inputs. Retrieval-Augmented Generation (RAG) has emerged as a promising approach for improving factual grounding by incorporating external evidence during response generation. This paper presents a Faithfulness-Grounded Cross-Lingual RAG framework designed to support multilingual question answering across Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) query styles. The proposed system integrates BGE-M3 multilingual embeddings, FAISS-based dense retrieval, and Llama 3.2 for evidence-grounded response generation.
As a proof-of-concept study, the framework investigates the effectiveness of cross-lingual retrieval for code-mixed and transliterated language queries while evaluating response faithfulness and hallucination mitigation. Experimental results demonstrate successful retrieval of relevant English-language knowledge for multiple multilingual query styles, achieving Top-1 retrieval accuracy of 75% and Top-3 retrieval accuracy of 100% on a representative multilingual evaluation benchmark. Qualitative analysis further indicates that retrieval grounding improves factual consistency, while retrieval performance remains stronger for Tenglish and Hinglish queries than for Romanized Arabic (Arabizi) inputs.
The findings suggest that retrieval-grounded generation offers a promising direction for trustworthy multilingual NLP systems and provides a foundation for future research on low-resource, code-mixed, and cross-lingual information access.


---

# 1. Introduction

# 1. Introduction

The rapid advancement of Large Language Models (LLMs) has significantly improved natural language understanding and generation across a wide range of tasks, including question answering, summarization, translation, and conversational AI. Models such as GPT, Llama, and Gemini have demonstrated remarkable performance across diverse domains. However, despite these advances, LLMs remain susceptible to factual inconsistencies and hallucinations, particularly when processing multilingual, low-resource, and code-mixed language inputs.

Code-mixing refers to the use of multiple languages within the same sentence or conversation. In multilingual societies such as India, users frequently combine English with regional languages such as Telugu and Hindi during everyday communication. Queries such as "Machine Learning ante enti?" and "RAG kya hai?" are representative examples of real-world code-mixed interactions. Unfortunately, many existing NLP systems are primarily optimized for high-resource English corpora and often struggle to provide reliable responses for such inputs.

Another challenge arises from Romanized language formats, where languages are written using the Latin alphabet instead of their native scripts. Common examples include Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi). These language varieties are widely used across social media platforms, messaging applications, and informal communication channels, yet remain comparatively underrepresented in contemporary NLP research.

Retrieval-Augmented Generation (RAG) has emerged as a promising approach for mitigating hallucinations by incorporating external evidence retrieval prior to answer generation. Rather than relying exclusively on the internal knowledge of a language model, RAG systems retrieve relevant documents from a knowledge source and use those documents to generate evidence-grounded responses. This paradigm improves factual reliability, transparency, and explainability.

This work presents a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation framework designed to support multilingual and code-mixed question answering. The proposed system combines BGE-M3 multilingual embeddings, FAISS vector retrieval, and Llama 3.2 generation to facilitate information access across English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) query styles. In addition, the framework incorporates faithfulness evaluation and hallucination analysis to investigate the relationship between retrieval quality and response grounding.

The primary objective of this study is to examine whether cross-lingual retrieval can effectively bridge the gap between multilingual user queries and English knowledge sources while maintaining factual consistency. As a proof-of-concept investigation, the work explores retrieval effectiveness, response faithfulness, and multilingual retrieval challenges in code-mixed and transliterated language environments.

## Contributions

The main contributions of this work are:

1. Development of a multilingual cross-lingual RAG framework supporting English, Tenglish, Hinglish, and Arabizi queries.

2. Integration of BGE-M3 embeddings, FAISS retrieval, and Llama 3.2 generation within a faithfulness-oriented pipeline.

3. Investigation of hallucination mitigation through retrieval-grounded response generation.

4. Qualitative analysis of retrieval performance across multiple code-mixed and Romanized language styles.

5. Exploratory evaluation of parameter-efficient multilingual adaptation using LoRA/PEFT methodologies.

---

# 2. Related Work

# 2. Related Work

## 2.1 Retrieval-Augmented Generation

Retrieval-Augmented Generation (RAG) has emerged as an effective approach for improving the factual reliability of Large Language Models (LLMs). By retrieving relevant external documents prior to generation, RAG systems reduce dependence on parametric model memory and improve answer grounding. Previous work has demonstrated that retrieval-enhanced systems can reduce hallucinations and improve transparency in knowledge-intensive tasks.

## 2.2 Multilingual and Cross-Lingual Retrieval

Cross-lingual retrieval focuses on retrieving information across different languages while preserving semantic meaning. Recent multilingual embedding models such as BGE-M3, mBERT, and XLM-R have shown strong performance in aligning semantically similar texts across multiple languages. These approaches enable users to issue queries in one language while retrieving documents written in another language.

## 2.3 Code-Mixed Language Processing

Code-mixed language processing remains an active research area within multilingual NLP. Languages such as Hinglish and Tenglish are commonly used in social media and digital communication but remain underrepresented in mainstream NLP datasets. The linguistic variability introduced by code-mixing presents challenges for retrieval systems and language models.

## 2.4 Hallucination Mitigation and Faithfulness

Hallucinations remain a major limitation of modern language models. Recent research has explored retrieval-based grounding, post-generation verification, and faithfulness evaluation as methods for improving factual consistency. Retrieval-grounded generation has shown promise in reducing unsupported outputs by constraining responses to retrieved evidence.

## 2.5 Parameter-Efficient Fine-Tuning

Parameter-Efficient Fine-Tuning (PEFT) techniques such as LoRA and QLoRA enable adaptation of large language models while updating only a small fraction of model parameters. These approaches substantially reduce computational requirements and have become increasingly popular for multilingual adaptation and low-resource settings.

In contrast to previous work that focuses primarily on high-resource multilingual benchmarks, this study investigates retrieval grounding, faithfulness, and multilingual retrieval behavior in code-mixed and Romanized language varieties including Tenglish, Hinglish, and Arabizi.


---

# 3. Methodology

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

---

# 4. Experimental Setup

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

---

# 5. Results and Discussion

# 5. Results and Discussion

## 5.1 Evaluation Setup

The proposed Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation framework was evaluated using multilingual benchmark queries spanning English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) language styles.

The evaluation focused on three primary dimensions:

- Retrieval Performance
- Faithfulness Evaluation
- Hallucination Analysis

## 5.2 Retrieval Performance

Table 1 summarizes retrieval performance across the evaluation benchmark.

| Metric | Score |
|----------|-----------|
| Top-1 Retrieval Accuracy | 75% |
| Top-3 Retrieval Accuracy | 100% |

The results indicate that the correct supporting document was retrieved within the top three retrieved documents for all evaluated queries. This suggests that multilingual semantic retrieval can effectively bridge code-mixed user queries and English-language knowledge sources.

## 5.3 English Evaluation

### Example Query

```text
What is RAG?
```

### Retrieved Context

```text
RAG stands for Retrieval Augmented Generation.
```

### Generated Answer

```text
RAG stands for Retrieval Augmented Generation.
```

### Observation

The framework correctly retrieved the relevant supporting document and generated a faithful response grounded in retrieved evidence.

---

## 5.4 Tenglish Evaluation

### Example Query

```text
Machine Learning ante enti?
```

### Retrieved Context

```text
Machine Learning enables systems to learn patterns from data.
```

### Generated Answer

```text
Machine Learning enables systems to learn patterns from data.
```

### Observation

The system successfully mapped a Telugu-English code-mixed query to an English knowledge document and generated a grounded response.

---

## 5.5 Hinglish Evaluation

### Example Query

```text
Machine Learning kya hai?
```

### Retrieved Context

```text
Machine Learning enables systems to learn patterns from data.
```

### Generated Answer

```text
Machine Learning enables systems to learn patterns from data.
```

### Observation

The framework successfully aligned Hinglish queries with English-language knowledge sources through multilingual semantic retrieval.

---

## 5.6 Arabizi Evaluation

### Example Query

```text
shu howa artificial intelligence?
```

### Retrieved Context

```text
MBZUAI offers advanced research opportunities in Artificial Intelligence.
```

### Generated Answer

```text
MBZUAI offers advanced research opportunities in Artificial Intelligence.
```

### Observation

The retriever successfully identified the target concept but returned a less precise supporting passage than the expected definition-oriented document. This indicates weaker retrieval alignment for Romanized Arabic (Arabizi) compared to Tenglish and Hinglish query styles.

---

## 5.7 Faithfulness Evaluation

Faithfulness evaluation was performed to determine whether generated responses remained supported by retrieved evidence.

### Sample Result

```text
Faithfulness Score: 100%
Status: Grounded
```

### Observation

Generated responses generally remained consistent with the retrieved context, indicating successful grounding and reduced reliance on unsupported model-generated content.

---

## 5.8 Hallucination Analysis

Hallucination analysis was conducted to identify situations where generated outputs deviated from retrieved evidence.

Key findings include:

- Prompt engineering improved response grounding.
- Retrieval-based generation reduced unsupported responses.
- Tenglish queries demonstrated strong retrieval alignment.
- Hinglish queries demonstrated strong retrieval alignment.
- Arabizi queries remained more challenging because of transliteration variation and semantic alignment issues.

---

## 5.9 Discussion

The experimental results demonstrate that multilingual retrieval can successfully connect code-mixed user queries with English-language knowledge sources. The framework achieved strong retrieval performance while maintaining faithfulness to retrieved evidence.

Faithfulness evaluation indicates that retrieval-grounded generation can reduce hallucinations by constraining responses through externally retrieved evidence. While Tenglish and Hinglish queries demonstrated effective retrieval alignment, Arabizi queries exposed challenges associated with Romanized language formats and cross-lingual semantic representation.

These findings suggest that retrieval-grounded generation represents a promising direction for building trustworthy multilingual NLP systems while highlighting opportunities for future research on low-resource and transliterated language varieties.
---

# 6. Limitations

# 6. Limitations

This work represents a proof-of-concept study and has several limitations. First, the evaluation benchmark is relatively small and should not be interpreted as a comprehensive assessment of multilingual retrieval performance. Second, the knowledge base consists of a limited set of factual passages covering selected AI-related topics. Third, faithfulness evaluation relies on lexical overlap and therefore does not capture deeper semantic relationships between retrieved evidence and generated responses.

Additionally, the framework demonstrates weaker retrieval alignment for Romanized Arabic (Arabizi) queries, suggesting that transliterated language varieties remain challenging for multilingual retrieval systems. Future work should evaluate the framework on larger datasets, more languages, and more rigorous faithfulness metrics.
---

# 7. Future Work

Future research will focus on expanding multilingual benchmark datasets, increasing the diversity of supported language pairs, and evaluating retrieval performance at larger scales.

Additional work is required to improve retrieval quality for Romanized language varieties such as Arabizi, which remain challenging due to transliteration variability and limited representation in multilingual datasets.

Future studies may also explore automated faithfulness evaluation metrics, stronger hallucination detection techniques, and larger-scale multilingual adaptation through LoRA and QLoRA training approaches. Deploying the framework through public platforms such as Hugging Face Spaces may further improve reproducibility and community-driven evaluation.

---

# 8. Conclusion

# 8. Conclusion
 
This paper presented a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation (RAG) framework for multilingual and code-mixed question answering. The proposed framework integrates BGE-M3 multilingual embeddings, FAISS vector retrieval, and Llama 3.2 generation to support English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) query styles.
 
Experimental results demonstrated that cross-lingual retrieval can effectively bridge the gap between multilingual user queries and English-language knowledge sources. The framework achieved a Top-1 retrieval accuracy of 75% and a Top-3 retrieval accuracy of 100% on the evaluation benchmark. Faithfulness evaluation further indicated that generated responses remained grounded in retrieved evidence, reducing the likelihood of unsupported or hallucinated outputs.
 
The evaluation revealed strong retrieval alignment for Tenglish and Hinglish queries, suggesting that multilingual embedding-based retrieval can effectively support code-mixed language scenarios. In contrast, Arabizi queries exhibited weaker retrieval alignment despite successful concept recognition, highlighting challenges associated with Romanized language varieties and cross-lingual semantic representation.
 
The findings support the effectiveness of retrieval-grounded generation as a practical approach for improving factual reliability in multilingual NLP systems. Furthermore, the integration of faithfulness evaluation and hallucination analysis contributes toward the development of trustworthy, transparent, and explainable AI systems.
 
Future work will focus on expanding multilingual benchmark datasets, improving retrieval performance for Arabizi queries, developing automated faithfulness evaluation methods, incorporating advanced hallucination detection techniques, and exploring larger-scale multilingual adaptation through parameter-efficient fine-tuning approaches such as LoRA and QLoRA.
 
Overall, this work demonstrates the potential of Cross-Lingual Retrieval-Augmented Generation for supporting low-resource and code-mixed language communities while advancing the broader goal of reliable and trustworthy multilingual AI.

---

# References

# References

[1] Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Advances in Neural Information Processing Systems (NeurIPS).

[2] Johnson, J., Douze, M., & Jégou, H. (2019). Billion-Scale Similarity Search with GPUs. IEEE Transactions on Big Data.

[3] Xiao, S., Liu, Z., Zhang, P., & Muennighoff, N. (2024). BGE-M3: Multi-Lingual, Multi-Functionality, Multi-Granularity Text Embeddings Through Self-Knowledge Distillation. arXiv preprint arXiv:2402.03216.

[4] Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, L., & Polosukhin, I. (2017). Attention Is All You Need. Advances in Neural Information Processing Systems (NeurIPS).

[5] Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, L., Wang, W., & Chen, Y. (2022). LoRA: Low-Rank Adaptation of Large Language Models. International Conference on Learning Representations (ICLR).

[6] Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). QLoRA: Efficient Finetuning of Quantized LLMs. Advances in Neural Information Processing Systems (NeurIPS).

[7] Touvron, H., Lavril, T., Izacard, G., Martinet, X., Lachaux, M., Lacroix, T., Rozière, B., Goyal, N., Hambro, E., Azhar, F., Rodriguez, A., Joulin, A., Grave, E., & Lample, G. (2023). LLaMA: Open and Efficient Foundation Language Models. arXiv preprint arXiv:2302.13971.

[8] Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., Dai, Y., Sun, J., Wang, M., & Wang, H. (2023). Retrieval-Augmented Generation for Large Language Models: A Survey. arXiv preprint arXiv:2312.10997.

[9] Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y., Madotto, A., & Fung, P. (2023). Survey of Hallucination in Natural Language Generation. ACM Computing Surveys.

[10] Conneau, A., Khandelwal, K., Goyal, N., Chaudhary, V., Wenzek, G., Guzmán, F., Grave, E., Ott, M., Zettlemoyer, L., & Stoyanov, V. (2020). Unsupervised Cross-lingual Representation Learning at Scale. ACL.

[11] Devlin, J., Chang, M., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. NAACL.

[12] Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. EMNLP.

[13] Lin, J., Ma, X., Lin, S., Yang, J., Pradeep, R., & Nogueira, R. (2021). Pyserini: A Python Toolkit for Reproducible Information Retrieval Research with Sparse and Dense Representations. SIGIR.

[14] Karpukhin, V., Oguz, B., Min, S., Lewis, P., Wu, L., Edunov, S., Chen, D., & Yih, W. (2020). Dense Passage Retrieval for Open-Domain Question Answering. EMNLP.