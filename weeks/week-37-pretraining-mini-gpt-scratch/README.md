# Week 37: Pretraining a Mini-GPT From Scratch

Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models · about 8 to 10 hours

[← Week 36](../week-36-transformers-self-attention-scratch/README.md) · [Week 38 →](../week-38-fine-tuning-llms-sft/README.md)

## What you'll learn

Clean corpus prep, next-token shifting, causal LM loss, gradient accumulation, cosine LR decay with warmup, validation perplexity.

## Where DSA, design patterns and system design show up

- **DSA & System Design:** Top-k / Nucleus (Top-p) Sampling (sorting/filtering probability distributions) + Sharded Streaming Data Loaders for datasets larger than RAM.

## The picture

```mermaid
flowchart LR
  subgraph s1["Autoregressive data shift"]
  n1["Input: [t0..t3]"]
  n2["Target: [t1..t4]"]
  n1 --> n2
  end
  n3["cosine LR warmup schedule"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Write a dataset loader slicing tokenized text into overlapping (x, y) context windows with zero off-by-one bugs. |
| [Silver](challenges/silver.md) | 60 to 90 min | Train a tiny decoder-only GPT (~10M–30M params on Colab/Kaggle free GPU) on a curated domain dataset and log train/val loss. |
| [Gold](challenges/gold.md) | about 2 hours | Implement greedy, temperature, top-k, and top-p decoding from scratch, showing sample quality evolution at 10%, 50%, and 100% of training. |
