# Week 36: Transformers & Self-Attention From Scratch

Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models · about 8 to 10 hours

[← Week 35](../week-35-cnns-sequence-models-multimodal/README.md) · [Week 37 →](../week-37-pretraining-mini-gpt-scratch/README.md)

## What you'll learn

Token + positional embeddings (sinusoidal & RoPE), Q/K/V, scaled dot-product attention, causal masking, multi-head attention, Pre-LN residual blocks, SwiGLU FFN.

## Where DSA, design patterns and system design show up

- **DSA & System Design:** All-to-all pairwise graph (O(n²) attention time & memory scaling vs. context length n) and why long contexts are expensive.

## The picture

```mermaid
flowchart LR
  subgraph s1["Decoder-only Transformer block anatomy"]
  n1["LayerNorm"]
  n2["Masked Multi-Head Attention"]
  n1 --> n2
  n3["+ Residual"]
  n2 --> n3
  n4["LayerNorm"]
  n3 --> n4
  n5["FFN"]
  n4 --> n5
  n6["+ Residual"]
  n5 --> n6
  end
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Implement single-head causal self-attention in PyTorch and visualize the lower-triangular mask heatmap. |
| [Silver](challenges/silver.md) | 60 to 90 min | Extend it into a batched MultiHeadAttention module and full TransformerBlock, verifying parameter counts and tensor shapes. |
| [Gold](challenges/gold.md) | about 2 hours | Plot attention weight heatmaps across heads for an example sentence and measure memory growth from context length 128 to 2048. |
