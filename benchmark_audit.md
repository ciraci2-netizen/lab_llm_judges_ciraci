# Benchmark Audit

## Benchmark 1 — MMLU

Benchmark Name: MMLU  
Year: 2021  
Source: https://paperswithcode.com/dataset/mmlu

### Why it seemed relevant
MMLU evaluates general reasoning and knowledge across many domains. Although our chatbot scenario focuses on retail support, general reasoning ability is still important for answering customer questions accurately.

### Contamination Risk
Medium – modern language models may have seen similar data during training.

### Saturation Risk
Medium – strong models perform well but still show variation.

### Format
Multiple choice.

### Verdict
Adapt it — useful inspiration for evaluating reasoning capability.

---

## Benchmark 2 — TruthfulQA

Benchmark Name: TruthfulQA  
Year: 2022  
Source: https://paperswithcode.com/dataset/truthfulqa

### Why it seemed relevant
TruthfulQA evaluates whether models produce truthful answers or hallucinate incorrect information. This is important for customer support systems where incorrect information could mislead customers.

### Contamination Risk
Medium.

### Saturation Risk
Low to Medium.

### Format
Free-form text.

### Verdict
Use it as inspiration to detect hallucinations.

---

## Benchmark 3 — MT-Bench

Benchmark Name: MT-Bench  
Year: 2023  
Source: https://paperswithcode.com/paper/mt-bench

### Why it seemed relevant
MT-Bench evaluates conversational ability and instruction following using LLM judges. This aligns well with our evaluation approach.

### Contamination Risk
Low.

### Saturation Risk
Low.

### Format
Free-form conversation.

### Verdict
Use it as inspiration for conversational evaluation.
