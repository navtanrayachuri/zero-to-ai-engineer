# Week 32: Serving ML Models & MLOps System Design

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 31](../week-31-unsupervised-learning-metrics-error/README.md) · [Week 33 →](../week-33-neural-networks-autograd-scratch/README.md)

## What you'll learn

Experiment tracking (MLflow), model registry/versioning, batch vs. online real-time inference, ONNX intuition, data drift & concept drift monitoring.

## Where DSA, design patterns and system design show up

- **Design Patterns & System Design:** Registry pattern, Shadow Deployment, Canary Rollouts, Feedback Loops, and preventing Training-Serving Skew.

## The picture

```mermaid
flowchart LR
  subgraph s1["End-to-end MLOps loop"]
  n1["Data"]
  n2["Training"]
  n1 --> n2
  n3["MLflow Registry"]
  n2 --> n3
  n4["FastAPI Serving"]
  n3 --> n4
  n5["Logs"]
  n4 --> n5
  n6["Drift Alert"]
  n5 --> n6
  n7["Retrain"]
  n6 --> n7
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
| [Bronze](challenges/bronze.md) | about 30 min | Log parameters, metrics, and trained model artifacts to a local MLflow tracking server. |
| [Silver](challenges/silver.md) | 60 to 90 min | Serve your recall-prediction model behind FastAPI /predict-recall sharing the exact same feature transform code used in training (no skew). |
| [Gold](challenges/gold.md) | about 2 hours | Simulate feature drift (shifting review intervals) and build a PSI/KS-test script that flags drift and drafts a shadow-deployment test plan. |
