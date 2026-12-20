# Week 39: Alignment & Preference Tuning (DPO, RLHF & Synthetic Data)

Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models · about 8 to 10 hours

[← Week 38](../week-38-fine-tuning-llms-sft/README.md) · [Week 40 →](../week-40-inference-optimization-quantization-serving/README.md)

## What you'll learn

Why SFT alone isn't enough, preference datasets (chosen vs. rejected), RLHF high-level loop (Reward Model + PPO), DPO intuition, GRPO/verifiable rewards intuition.

## Where DSA, design patterns and system design show up

- **DSA & System Design:** Pairwise Ranking (Bradley-Terry / Elo intuition) and designing a Data Flywheel with deduplication/filtering to prevent model collapse.

## The picture

```mermaid
flowchart LR
  subgraph s1["3-stage RLHF"]
  n1["SFT"]
  n2["Reward Model"]
  n1 --> n2
  n3["PPO"]
  n2 --> n3
  end
  subgraph s2["streamlined DPO"]
  n4["SFT"]
  n5["Direct Preference Optimization"]
  n4 --> n5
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
| [Bronze](challenges/bronze.md) | about 30 min | Create a 100-pair preference dataset contrasting grounded concise answers with hallucinated verbose ones. |
| [Silver](challenges/silver.md) | 60 to 90 min | Run a short DPO training pass on your Week 38 SFT checkpoint and evaluate preference win-rate with a blind judge prompt. |
| [Gold](challenges/gold.md) | about 2 hours | Build a synthetic data generation + near-duplicate hash filtering + quality-scoring pipeline. |
