# Week 35: CNNs, Sequence Models & Multimodal Intuition

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 34](../week-34-deep-learning-pytorch/README.md) · [Week 36 →](../week-36-transformers-self-attention-scratch/README.md)

## What you'll learn

Convolutions, pooling, ResNet skip connections, RNN/LSTM bottlenecks, encoder-decoder intuition, contrastive learning (CLIP).

## Where DSA, design patterns and system design show up

- **DSA:** 2D Sliding Window (convolution kernels) and Dynamic Programming / Recurrence (hidden-state propagation across time).

## The picture

```mermaid
flowchart LR
  n1["Side-by-side comparison of sequential RNN token processing"]
  n2["parallel Transformer matrix attention"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Build a minimal CNN block in PyTorch and verify output tensor shapes at every layer. |
| [Silver](challenges/silver.md) | 60 to 90 min | Train a tiny character-level RNN/GRU to generate study-topic names and document its long-range memory breakdown. |
| [Gold](challenges/gold.md) | about 2 hours | Build a multimodal search prototype indexing diagram images + text captions into a shared CLIP embedding space. |

## Phase capstone

This week finishes Phase 5. Ship **ScholarStack v0.5: a trained, tracked, served and drift-monitored model predicting flashcard recall probability (forgetting curve), plus a PyTorch neural model.** Tag the release `v0.5.0` on GitHub.
