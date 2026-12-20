# Week 17: Load, Stress & Performance Engineering

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 16](../week-16-end-end-e2e-testing/README.md) · [Week 18 →](../week-18-docker-compose-ci-cd/README.md)

## What you'll learn

Latency percentiles (p50, p95, p99), throughput (RPS), k6 or Locust, profiling Python (py-spy/cProfile).

## Where DSA, design patterns and system design show up

- **System Design:** Little's Law (L = λW — concurrency = throughput × latency), Amdahl's Law (parallel speedup ceiling), tail-latency amplification, and bottleneck identification (CPU vs. RAM vs. DB pool).

## The picture

```mermaid
flowchart LR
  n1["Latency percentile distribution curve showing why p99 matters more than averages"]
  n2["bottleneck diagnostic flowchart"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Write a Locust or k6 script simulating 50 concurrent users hitting read endpoints and capture p50/p95/p99. |
| [Silver](challenges/silver.md) | 60 to 90 min | Deliberately induce an N+1 query bottleneck, verify it with cProfile/load charts, fix it, and document the before/after delta. |
| [Gold](challenges/gold.md) | about 2 hours | Run a soak test and a 10× spike test, use Little's Law to estimate required DB pool size, and document the breaking-point RPS. |
