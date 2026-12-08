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
Retrieval-based generation reduced unsuppor# 5. Results and Discussion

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

These findings suggest that retrieval-grounded generation represents a promising direction for building trustworthy multilingual NLP systems while highlighting opportunities for future research on low-resource and transliterated language varieties.ted responses.
Multilingual retrieval performed strongly for Tenglish and Hinglish.
Arabizi retrieval requires further optimization.
Discussion
Experimental results demonstrate that multilingual retrieval can successfully bridge code-mixed user queries and English knowledge sources.

The framework achieved strong retrieval performance while maintaining faithfulness to retrieved evidence.

However, performance differences between Tenglish, Hinglish, and Arabizi suggest that cross-lingual representation alignment remains an open research challenge for Romanized language varieties.