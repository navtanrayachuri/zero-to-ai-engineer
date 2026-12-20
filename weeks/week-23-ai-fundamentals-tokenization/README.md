# Week 23: AI Fundamentals & Tokenization Internals

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 22](../week-22-monitoring-observability-incident-response/README.md) · [Week 24 →](../week-24-integrating-ai-models-into/README.md)

## What you'll learn

Rule-based vs. ML vs. GenAI, tokens & context windows, next-token prediction, temperature/top-p/top-k, embeddings intuition, API models vs. open-weight local models (Ollama).

## Where DSA, design patterns and system design show up

- **DSA:** Byte-Pair Encoding (BPE) greedy merge algorithm (hash-counted adjacent pairs merged iteratively).

## The picture

```mermaid
flowchart LR
  n1["Text"]
  n2["BPE Tokenizer"]
  n1 --> n2
  n3["Token IDs"]
  n2 --> n3
  n4["Forward Pass"]
  n3 --> n4
  n5["Probability Distribution"]
  n4 --> n5
  n6["Sampling"]
  n5 --> n6
  n7["Next Token loop"]
  n6 --> n7
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Inspect token counts and cost differences across 3 prompt styles using a tokenizer library (tiktoken). |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement a tiny educational BPE tokenizer trainer in pure Python on a paragraph of text and visualize the merge rules. |
| [Gold](challenges/gold.md) | about 2 hours | Build a cost-and-latency estimator comparing token budgets for 1k, 100k, and 1M monthly queries across commercial and local models. |
