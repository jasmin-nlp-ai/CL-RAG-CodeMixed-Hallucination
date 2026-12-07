# QLoRA Experiment

## Objective

Explore parameter-efficient fine-tuning for multilingual question-answering using LoRA adapters.

---

## Environment

GPU:
Tesla T4

Frameworks:
- Transformers 5.20.2
- PEFT 0.21.2
- TRL 1.19.0
- PyTorch 2.11.0

---

## Base Model

TinyLlama-1.1B-Chat

---

## Dataset

Custom multilingual instruction dataset

Languages:

- English
- Telugu-English (Tenglish)
- Hindi-English (Hinglish)
- Romanized Arabic (Arabizi)

Total Examples:

120

---

## LoRA Configuration

Rank (r): 16

Alpha: 32

Dropout: 0.05

Target Modules:

- q_proj
- v_proj

---

## Trainable Parameters

Trainable Parameters:

2,252,800

Total Parameters:

1,102,301,184

Trainable Percentage:

0.2044%

---

## Results

Successfully configured a parameter-efficient fine-tuning pipeline using LoRA adapters.

Verified:

- GPU availability
- Model loading
- LoRA adapter attachment
- Dataset preparation
- Tokenization pipeline
- Trainable parameter reduction

---

## Observation

The multilingual LoRA workflow was successfully configured and validated.

Due to limited dataset size and trainer compatibility issues, full-scale fine-tuning and comparative evaluation remain future work.

---

## Future Work

- Larger instruction dataset (1000+ examples)
- Full LoRA/QLoRA training
- Evaluation before vs after fine-tuning
- Faithfulness comparison
- Hallucination reduction analysis