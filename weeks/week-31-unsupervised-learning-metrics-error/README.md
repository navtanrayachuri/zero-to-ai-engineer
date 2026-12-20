# Week 31: Unsupervised Learning, Metrics & Error Analysis

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 30](../week-30-classical-ml-fundamentals-tree/README.md) · [Week 32 →](../week-32-serving-ml-models-mlops/README.md)

## What you'll learn

K-Means, hierarchical clustering, PCA dimensionality reduction, precision/recall/F1, ROC-AUC vs. PR-AUC (imbalanced data), calibration, SHAP explanations.

## Where DSA, design patterns and system design show up

- **DSA:** Iterative convergence algorithms (Lloyd's K-Means loop) and Top-k selection with heaps.

## The picture

```mermaid
flowchart LR
  n1["Confusion matrix anatomy mapping TP/FP/FN/TN to Precision, Recall, and F1"]
  n2["business trade-off arrows"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Cluster similar flashcards using K-Means on TF-IDF/embedding vectors and plot 2D PCA projections. |
| [Silver](challenges/silver.md) | 60 to 90 min | Evaluate an imbalanced recall dataset with PR-AUC, threshold tuning, and a confusion-matrix error breakdown. |
| [Gold](challenges/gold.md) | about 2 hours | Generate SHAP explanations for individual predictions and write a Model Card documenting intended use, metrics, and failure modes. |
