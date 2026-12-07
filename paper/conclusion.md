Conclusion
This project presented a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation (RAG) framework for multilingual and code-mixed question answering. The system integrated BGE-M3 multilingual embeddings, FAISS vector retrieval, and Llama 3.2 generation to support English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) queries.

Experimental results demonstrated that cross-lingual retrieval can successfully bridge the gap between code-mixed user queries and English knowledge sources. The framework achieved a Top-1 Accuracy of 75% and a Top-3 Accuracy of 100% on the benchmark dataset. Faithfulness evaluation further showed that generated responses remained grounded in retrieved evidence, reducing the likelihood of hallucinated outputs.

The evaluation revealed strong performance on Tenglish and Hinglish queries, indicating effective cross-lingual semantic alignment using multilingual embeddings. Arabizi evaluation demonstrated successful concept recognition but weaker retrieval alignment, suggesting that Romanized Arabic remains a challenging retrieval domain requiring further optimization.

The project highlights the effectiveness of retrieval-augmented generation as a practical strategy for improving factual reliability in multilingual NLP systems. Furthermore, the integration of faithfulness evaluation and hallucination analysis contributes to the development of trustworthy and explainable AI systems.

Future work will focus on expanding multilingual benchmark datasets, improving Arabizi retrieval performance, developing automated faithfulness scoring methods, integrating advanced hallucination detection techniques, and deploying the framework through public platforms such as Hugging Face Spaces.

Overall, the proposed framework demonstrates the potential of Cross-Lingual Retrieval-Augmented Generation for supporting low-resource and code-mixed language communities while advancing the broader objective of reliable and trustworthy multilingual AI.