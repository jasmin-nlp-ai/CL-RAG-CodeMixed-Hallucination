Results and Discussion
Evaluation Setup
The proposed Cross-Lingual Retrieval-Augmented Generation framework was evaluated using multilingual benchmark datasets containing English, Telugu-English (Tenglish), Hindi-English (Hinglish), and Romanized Arabic (Arabizi) queries.

The evaluation focused on:

Top-1 Retrieval Accuracy
Top-3 Retrieval Accuracy
Faithfulness Evaluation
Hallucination Analysis
Retrieval Performance
Top-1 Accuracy
75%
Top-3 Accuracy
100%
Results indicate that the correct document was successfully retrieved within the top three retrieved documents for all benchmark queries.

Tenglish Evaluation
Example Query:

Machine Learning ante enti?
Retrieved Context:

Machine Learning enables systems to learn patterns from data.
Generated Answer:

Machine Learning enables systems to learn patterns from data.
Observation:

Successful retrieval and grounded generation were achieved.

Hinglish Evaluation
Example Query:

Machine Learning kya hai?
Retrieved Context:

Machine Learning enables systems to learn patterns from data.
Generated Answer:

Machine Learning enables systems to learn patterns from data.
Observation:

The system successfully aligned Hinglish queries with English knowledge documents.

Arabizi Evaluation
Example Query:

shu howa artificial intelligence?
Retrieved Context:

MBZUAI offers advanced research opportunities in Artificial Intelligence.
Generated Answer:

MBZUAI offers advanced research opportunities in Artificial Intelligence.
Observation:

The retriever successfully detected the target concept but failed to retrieve the most appropriate definition document. This indicates weaker retrieval alignment for Romanized Arabic compared to Tenglish and Hinglish.

Faithfulness Evaluation
Sample Result:

Faithfulness Score: 100%
Status:

Grounded
Observation:

Generated answers were generally supported by retrieved evidence, indicating successful grounding.

Hallucination Analysis
The project analyzed situations where retrieval and generation produced inconsistent outputs.

Key Findings:

Prompt engineering improved answer grounding.
Retrieval-based generation reduced unsupported responses.
Multilingual retrieval performed strongly for Tenglish and Hinglish.
Arabizi retrieval requires further optimization.
Discussion
Experimental results demonstrate that multilingual retrieval can successfully bridge code-mixed user queries and English knowledge sources.

The framework achieved strong retrieval performance while maintaining faithfulness to retrieved evidence.

However, performance differences between Tenglish, Hinglish, and Arabizi suggest that cross-lingual representation alignment remains an open research challenge for Romanized language varieties.