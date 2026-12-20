# Week 30: Classical ML Fundamentals & Tree Algorithms

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 29](../week-29-just-time-math-ml/README.md) · [Week 31 →](../week-31-unsupervised-learning-metrics-error/README.md)

## What you'll learn

Train/val/test splits, data leakage prevention, linear/logistic regression, decision trees, random forests, gradient boosting (XGBoost/LightGBM), bias-variance trade-off, L1/L2 regularization.

## Where DSA, design patterns and system design show up

- **DSA:** Greedy Algorithms (how decision trees pick the best split locally at each node) and Quickselect / Sorting (k-NN search intuition).

## The picture

```mermaid
flowchart LR
  subgraph s1["Leakage-free ML pipeline"]
  n1["Raw Data"]
  n2["Split FIRST"]
  n1 --> n2
  n3["Fit Transform on Train Only"]
  n2 --> n3
  n4["Train"]
  n3 --> n4
  n5["Tune on Val"]
  n4 --> n5
  n6["Test"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Train a logistic regression model predicting flashcard recall using a clean sklearn.pipeline.Pipeline. |
| [Silver](challenges/silver.md) | 60 to 90 min | Compare Logistic Regression, Random Forest, and LightGBM with 5-fold cross-validation and proper preprocessing. |
| [Gold](challenges/gold.md) | about 2 hours | Engineer domain features (time since review, difficulty, streak) and diagnose overfitting via learning curves. |
