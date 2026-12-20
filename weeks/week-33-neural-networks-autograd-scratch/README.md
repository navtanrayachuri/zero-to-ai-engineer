# Week 33: Neural Networks & Autograd from Scratch (NumPy)

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 32](../week-32-serving-ml-models-mlops/README.md) · [Week 34 →](../week-34-deep-learning-pytorch/README.md)

## What you'll learn

Perceptrons, activations (ReLU, Sigmoid, GELU, Softmax), forward pass, MSE/Cross-Entropy loss, vanishing/exploding gradients, SGD vs. Adam.

## Where DSA, design patterns and system design show up

- **DSA:** Computational Graph + Reverse-Mode Topological Sort (the exact algorithm powering backpropagation / autodiff).

## The picture

```mermaid
flowchart LR
  n1["Computational graph of a tiny 2-layer MLP showing forward values on top arrows and backward gradients on bottom arrows"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Implement relu, sigmoid, softmax, and numerically stable cross-entropy (log-sum-exp). |
| [Silver](challenges/silver.md) | 60 to 90 min | Build a tiny scalar autograd engine (with explicit topological sort .backward()) verified by numerical gradient checking. |
| [Gold](challenges/gold.md) | about 2 hours | Train a 2-layer MLP from scratch in NumPy on a non-linear 2D dataset (spiral/moons) and plot its evolving decision boundary. |
