# Week 25: Embeddings & Vector Search Internals

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 24](../week-24-integrating-ai-models-into/README.md) · [Week 26 →](../week-26-retrieval-augmented-generation-rag/README.md)

## What you'll learn

Dense vector intuition, cosine similarity vs. dot product vs. Euclidean distance, chunking strategies, pgvector vs. Qdrant/Chroma, metadata filtering.

## Where DSA, design patterns and system design show up

- **DSA:** Nearest Neighbor Search — brute-force O(n·d) vs. HNSW (Hierarchical Navigable Small World) layered proximity graphs and IVF (clustering buckets).
- **System Design:** Index-time vs. query-time latency/recall trade-offs, pre-filtering vs. post-filtering.

## The picture

```mermaid
flowchart LR
  n1["Document"]
  n2["Chunker"]
  n1 --> n2
  n3["Embedding Model"]
  n2 --> n3
  n4["HNSW layered graph index"]
  n3 --> n4
  n5["Query Embedding"]
  n5 --> n4
  n6["Top-k Similarity Search"]
  n6 --> n5
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Embed 50 study notes, compute cosine similarities in NumPy, and print top-3 matches for 5 test questions. |
| [Silver](challenges/silver.md) | 60 to 90 min | Enable pgvector in Postgres, store chunk embeddings with metadata (deck_id, subject), and expose filtered similarity search. |
| [Gold](challenges/gold.md) | about 2 hours | Compare 3 chunking strategies (200 tokens, 500 tokens, semantic sections) and measure recall@k vs. latency on a 30-question test set. |
