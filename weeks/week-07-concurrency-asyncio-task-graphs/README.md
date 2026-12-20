# Week 7: Concurrency, Asyncio & Task Graphs

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 6](../week-06-modern-python-typing-tries/README.md) · [Week 8 →](../week-08-packaging-tooling-phase-1/README.md)

## What you'll learn

Processes vs. threads vs. coroutines, GIL intuition, asyncio (async/await, gather, TaskGroup), httpx, semaphores, concurrent.futures.

## Where DSA, design patterns and system design show up

- **DSA:** Graphs & Topological Sort (Kahn's algorithm) for ordering dependent async tasks without cycles.
- **Design Patterns & System Design:** Producer-Consumer queue pattern, Bulkhead (semaphore concurrency cap), I/O-bound vs. CPU-bound scaling.

## The picture

```mermaid
gantt
  title Three 1-second API calls
  dateFormat ss
  axisFormat %Ss
  section Sequential (3 s)
  call A :a1, 00, 1s
  call B :a2, after a1, 1s
  call C :a3, after a2, 1s
  section asyncio.gather (about 1 s)
  call A :b1, 00, 1s
  call B :b2, 00, 1s
  call C :b3, 00, 1s
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Rewrite 5 sequential sleep-based simulated API calls into concurrent asyncio.gather calls and verify speedup. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build an async web metadata fetcher with httpx, a Semaphore(5) bulkhead limit, retries, and per-URL timeout handling. |
| [Gold](challenges/gold.md) | about 2 hours | Write a topological task runner that executes independent stages in parallel via asyncio and raises a clear error on circular dependencies. |
