# Week 11: Data Engineering — Pandas & DuckDB vs. PySpark

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 10](../week-10-sql-nosql-connections-transactions/README.md) · [Week 12 →](../week-12-fastapi-fundamentals-api-design/README.md)

## What you'll learn

DataFrames, vectorization, cleaning missing values, joins, aggregations, Parquet vs. CSV, DuckDB for local analytics, PySpark architecture (Driver, Executors, Partitions, Lazy Evaluation, Shuffles).

## Where DSA, design patterns and system design show up

- **DSA:** External Merge Sort, Hash Partitioning, and MapReduce (map/shuffle/reduce) algorithms for data bigger than RAM.
- **System Design:** Batch vs. Stream processing, data skew & hot partitions, when to choose Pandas vs. DuckDB vs. PySpark.

## The picture

```mermaid
flowchart LR
  n1["Single-node RAM execution (Pandas)"]
  subgraph s1["distributed Spark cluster execution"]
  n2["Driver"]
  n3["Workers"]
  n2 --> n3
  n4["Partition Shuffle"]
  n3 --> n4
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
| [Bronze](challenges/bronze.md) | about 30 min | Load a Parquet dataset of study events in both Pandas and PySpark and compute identical summary stats. |
| [Silver](challenges/silver.md) | 60 to 90 min | Vectorize a slow Pandas loop, then rewrite an ETL job in PySpark avoiding .collect() and minimizing expensive shuffles. |
| [Gold](challenges/gold.md) | about 2 hours | Benchmark 10k, 1M, and 10M synthetic rows comparing runtime and peak RAM across Pandas, DuckDB, and PySpark with a clear decision matrix. |
