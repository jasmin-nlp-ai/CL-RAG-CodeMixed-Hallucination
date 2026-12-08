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