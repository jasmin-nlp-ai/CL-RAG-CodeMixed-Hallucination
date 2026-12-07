Final Research Summary
Objective
Develop a Faithfulness-Grounded Cross-Lingual Retrieval-Augmented Generation system for low-resource and code-mixed languages.

Supported Languages
✅ English

✅ Telugu-English (Tenglish)

✅ Hindi-English (Hinglish)

✅ Romanized Arabic (Arabizi)

Models
Embedding Model: BGE-M3

Vector Database: FAISS

Generator: Llama 3.2 via Ollama

Evaluation Results
Top-1 Accuracy: 75%

Top-3 Accuracy: 100%

Faithfulness Evaluation: Grounded responses generated successfully on benchmark queries.

Findings
Tenglish queries achieved successful retrieval and generation.

Hinglish queries achieved successful retrieval and generation.

Arabizi queries demonstrated concept recognition but weaker retrieval alignment.

Prompt engineering improved grounding and reduced hallucinated outputs.

Future Work
Larger multilingual benchmark datasets
Improved Arabizi retrieval alignment
Automated hallucination detection
Hugging Face deployment