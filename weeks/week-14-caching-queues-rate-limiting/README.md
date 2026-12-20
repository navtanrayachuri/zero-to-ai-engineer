# Week 14: Caching, Queues, Rate Limiting & LRU Internals

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 13](../week-13-api-security-auth-defense/README.md) · [Week 15 →](../week-15-unit-integration-testing-pytest/README.md)

## What you'll learn

Redis (GET/SET/TTL, cache invalidation), async background jobs (FastAPI BackgroundTasks vs. Celery/RQ), webhooks intuition.

## Where DSA, design patterns and system design show up

- **DSA:** LRU Cache from scratch (Doubly Linked List + Hash Map for O(1) get/put) and Token Bucket / Sliding Window Log rate-limiting algorithms.
- **Design Patterns & System Design:** Observer / Pub-Sub, Cache-Aside vs. Write-Through, Backpressure, and decoupling slow work via queues.

## The picture

```mermaid
flowchart LR
  subgraph s1["Cache-aside read path"]
  n1["API"]
  n2["Redis hit/miss"]
  n1 --> n2
  n3["Postgres"]
  n2 --> n3
  n4["populate TTL"]
  n3 --> n4
  end
  n5["LRU doubly-linked-list eviction diagram"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Cache /analytics/summary in Redis with a 60-second TTL and measure latency drop. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement an O(1) LRU Cache from scratch (passing strict unit tests) and a Redis sliding-window rate limiter returning 429 + Retry-After. |
| [Gold](challenges/gold.md) | about 2 hours | Offload bulk CSV flashcard imports to a background queue worker with a polling /jobs/{id} status endpoint and backpressure limits. |

## Phase capstone

This week finishes Phase 2. Ship **ScholarStack v0.2: a containerized FastAPI backend with PostgreSQL, Redis caching and a PySpark analytics pipeline.** Tag the release `v0.2.0` on GitHub.
