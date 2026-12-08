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
