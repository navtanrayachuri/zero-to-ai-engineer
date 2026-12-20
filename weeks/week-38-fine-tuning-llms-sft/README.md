# Week 38: Fine-Tuning LLMs — SFT, LoRA & QLoRA

Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models · about 8 to 10 hours

[← Week 37](../week-37-pretraining-mini-gpt-scratch/README.md) · [Week 39 →](../week-39-alignment-preference-tuning-dpo/README.md)

## What you'll learn

Base vs. Instruct models, chat templates, Supervised Fine-Tuning (SFT), assistant-only loss masking, catastrophic forgetting, LoRA & QLoRA 4-bit.

## Where DSA, design patterns and system design show up

- **DSA & Design Patterns:** Low-Rank Matrix Factorization (W' = W + α/r · BA reducing trainable params by >95%) + Plugin / Adapter Pattern (hot-swapping tiny per-tenant LoRA adapters on one shared base model).

## The picture

```mermaid
flowchart LR
  n1["Frozen base matrix W in parallel with trainable low-rank adapters A and B"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Format 500 domain Q&A pairs into a strict chat JSONL dataset and verify assistant-only label masking. |
| [Silver](challenges/silver.md) | 60 to 90 min | Fine-tune a small open-weight model (1B–3B) using LoRA/QLoRA on a free Colab/Kaggle GPU and compare before/after eval scores. |
| [Gold](challenges/gold.md) | about 2 hours | Run an ablation comparing LoRA ranks (r=8, r=16, r=32) on task accuracy, trainable param count, and general-benchmark forgetting. |
