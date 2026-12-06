Final Research Summary
Objective
Develop a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation system for low-resource and code-mixed languages.

Supported Languages
✅ English

✅ Telugu-English (Tenglish)

✅ Hindi-English (Hinglish)

✅ Romanized Arabic (Arabizi)

Models Used
Embedding Model: BGE-M3

Vector Database: FAISS

Generator: Llama 3.2 (Ollama)

Evaluation Results
Top-1 Accuracy: 75%

Top-3 Accuracy: 100%

Faithfulness Score: 100% (Current Sample Evaluation)

Findings
Tenglish queries achieved successful retrieval and generation.

Hinglish queries achieved successful retrieval and generation.

Arabizi queries demonstrated concept recognition but weaker retrieval alignment.

Prompt engineering improved grounding and reduced hallucinated outputs.

Future Work
Larger multilingual benchmark datasets
Improved Arabizi retrieval alignment
Automated faithfulness scoring
Hugging Face deployment
Advanced hallucination detection