# 8. Conclusion
 
This paper presented a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation (RAG) framework for multilingual and code-mixed question answering. The proposed framework integrates BGE-M3 multilingual embeddings, FAISS vector retrieval, and Llama 3.2 generation to support English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) query styles.
 
Experimental results demonstrated that cross-lingual retrieval can effectively bridge the gap between multilingual user queries and English-language knowledge sources. The framework achieved a Top-1 retrieval accuracy of 75% and a Top-3 retrieval accuracy of 100% on the evaluation benchmark. Faithfulness evaluation further indicated that generated responses remained grounded in retrieved evidence, reducing the likelihood of unsupported or hallucinated outputs.
 
The evaluation revealed strong retrieval alignment for Tenglish and Hinglish queries, suggesting that multilingual embedding-based retrieval can effectively support code-mixed language scenarios. In contrast, Arabizi queries exhibited weaker retrieval alignment despite successful concept recognition, highlighting challenges associated with Romanized language varieties and cross-lingual semantic representation.
 
The findings support the effectiveness of retrieval-grounded generation as a practical approach for improving factual reliability in multilingual NLP systems. Furthermore, the integration of faithfulness evaluation and hallucination analysis contributes toward the development of trustworthy, transparent, and explainable AI systems.
 
Future work will focus on expanding multilingual benchmark datasets, improving retrieval performance for Arabizi queries, developing automated faithfulness evaluation methods, incorporating advanced hallucination detection techniques, and exploring larger-scale multilingual adaptation through parameter-efficient fine-tuning approaches such as LoRA and QLoRA.
 
Overall, this work demonstrates the potential of Cross-Lingual Retrieval-Augmented Generation for supporting low-resource and code-mixed language communities while advancing the broader goal of reliable and trustworthy multilingual AI.
