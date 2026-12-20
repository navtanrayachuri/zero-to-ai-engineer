# Week 9: SQL Mastery, B-Trees & Relational Design

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 8](../week-08-packaging-tooling-phase-1/README.md) · [Week 10 →](../week-10-sql-nosql-connections-transactions/README.md)

## What you'll learn

Tables, PK/FK constraints, normalization (1NF–3NF), JOINs, GROUP BY, HAVING, CTEs, window functions (RANK, LAG), EXPLAIN QUERY PLAN.

## Where DSA, design patterns and system design show up

- **DSA:** B-Tree & B+Tree balanced search tree mechanics (why database indexes turn O(n) scans into O(log n) disk lookups).
- **System Design:** Normalization vs. denormalization, read-heavy vs. write-heavy schema trade-offs.

## The picture

```mermaid
flowchart LR
  n1["Entity-Relationship Diagram (ERD) for users, decks, flashcards, and review_events"]
  n2["B+Tree leaf-node linked scan diagram"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Design the 4-table SQLite schema and write 8 core CRUD/aggregation queries. |
| [Silver](challenges/silver.md) | 60 to 90 min | Solve 5 analytical SQL challenges (7-day rolling streak, hardest decks by fail rate, retention cohort) using CTEs and window functions. |
| [Gold](challenges/gold.md) | about 2 hours | Benchmark a query on 500,000 review events before and after adding composite indexes, documenting EXPLAIN ANALYZE results. |
