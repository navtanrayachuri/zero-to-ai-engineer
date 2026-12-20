# Week 26: Retrieval-Augmented Generation (RAG) Architecture

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 25](../week-25-embeddings-vector-search/README.md) · [Week 27 →](../week-27-ai-agents-tool-calling/README.md)

## What you'll learn

Hybrid search (BM25 + dense vectors), cross-encoder reranking, citation grounding, abstention ("I don't know"), incremental re-indexing.

## Where DSA, design patterns and system design show up

- **DSA:** Inverted Index (how BM25 keyword search works in O(1) term lookup) + Reciprocal Rank Fusion (RRF) merging ranked lists.
- **System Design:** CQRS-style split between Offline Indexing Pipeline (write-heavy/async) and Online Retrieval + Generation Pipeline (read-heavy/low-latency).

## The picture

```mermaid
flowchart LR
  subgraph s1["Offline Indexing Pipeline"]
  n1["Docs"]
  n2["Hash Check"]
  n1 --> n2
  n3["Chunk"]
  n2 --> n3
  n4["Embed"]
  n3 --> n4
  n5["DB"]
  n4 --> n5
  end
  subgraph s2["Online Serving Pipeline"]
  n6["Query"]
  n7["Hybrid Search"]
  n6 --> n7
  n8["RRF"]
  n7 --> n8
  n9["Rerank"]
  n8 --> n9
  n10["LLM + Citations"]
  n9 --> n10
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
| [Bronze](challenges/bronze.md) | about 30 min | Connect pgvector search to an LLM to answer student questions strictly using retrieved notes with inline citations. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement a tiny Inverted Index + RRF merger in Python combining keyword scores with dense vector rankings. |
| [Gold](challenges/gold.md) | about 2 hours | Add content-hash incremental re-indexing (skip unchanged docs) and confidence-threshold refusal logic. |
