# Week 29: Just-in-Time Math for ML (Visual & Code-First)

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 28](../week-28-llm-evaluations-guardrails-security/README.md) · [Week 30 →](../week-30-classical-ml-fundamentals-tree/README.md)

## What you'll learn

Vectors, matrices, dot products, matrix multiplication, derivatives/partial derivatives, chain rule, probability/distributions, Bayes' theorem, cross-entropy intuition.

## Where DSA, design patterns and system design show up

- **DSA:** Memoization / Dynamic Programming preview (why caching intermediate values makes gradients fast) + matrix multiplication complexity (O(n³) intuition).

## The picture

```mermaid
flowchart LR
  n1["Gradient descent rolling down a 2D loss landscape showing learning rate too small"]
  n2["optimal"]
  n3["overshooting"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Implement dot product, cosine similarity, and matrix multiplication in pure Python, then verify against NumPy. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement 1D and 2D gradient descent in NumPy to minimize a quadratic loss function and plot convergence curves. |
| [Gold](challenges/gold.md) | about 2 hours | Build an animation showing how learning rate and feature scaling affect gradient descent paths on an elongated valley. |
