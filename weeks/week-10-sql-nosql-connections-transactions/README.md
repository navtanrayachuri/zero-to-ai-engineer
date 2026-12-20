# Week 10: SQL & NoSQL Connections, Transactions & Persistence Patterns

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 9](../week-09-sql-mastery-b-trees/README.md) · [Week 11 →](../week-11-data-engineering-pandas-duckdb/README.md)

## What you'll learn

PostgreSQL (psycopg/SQLAlchemy 2.0), migrations (Alembic), MongoDB (pymongo), parameterized queries (SQL injection defense).

## Where DSA, design patterns and system design show up

- **Design Patterns:** Repository, Unit of Work (atomic multi-table transactions), and Adapter (unified SQL/NoSQL interface).
- **System Design:** ACID transactions vs. BASE eventual consistency, connection pooling, Polyglot Persistence (right DB for the data shape).

## The picture

```mermaid
flowchart LR
  n1["Relational row/join model"]
  n2["document store nested JSON model"]
  n3["connection pool lifecycle"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Spin up Postgres and MongoDB via docker-compose.yml and run basic CRUD scripts against both. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build a SQLAlchemy Repository + Unit of Work layer with Alembic migrations, proving parameterized queries block ' OR 1=1 --. |
| [Gold](challenges/gold.md) | about 2 hours | Build a dual-store adapter saving structured flashcards in Postgres and flexible study-note snapshots in MongoDB, plus a 1-page trade-off spec. |
