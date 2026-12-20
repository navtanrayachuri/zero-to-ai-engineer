# Week 24: Integrating AI Models into Production APIs

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 23](../week-23-ai-fundamentals-tokenization/README.md) · [Week 25 →](../week-25-embeddings-vector-search/README.md)

## What you'll learn

Prompt engineering (few-shot, system prompts, delimiters), strict structured outputs (JSON Schema / Pydantic), SSE token streaming, fallback routing.

## Where DSA, design patterns and system design show up

- **Design Patterns:** Adapter (unified multi-provider LLM client), Gateway (centralized auth/cost/logging), Circuit Breaker (provider outage failover), and Semantic Cache.

## The picture

```mermaid
flowchart LR
  subgraph s1["Resilient LLM gateway"]
  n1["Client"]
  n2["FastAPI"]
  n1 --> n2
  n3["Semantic Cache"]
  n2 --> n3
  n4["Primary Model"]
  n3 --> n4
  n5["Fallback Model"]
  n4 --> n5
  n6["Pydantic Validator"]
  n5 --> n6
  n7["SSE Stream"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Add a /generate-flashcards endpoint converting pasted lecture notes into validated Pydantic Flashcard JSON objects. |
| [Silver](challenges/silver.md) | 60 to 90 min | Stream tutor explanations token-by-token via SSE with automatic circuit-breaker fallback to a backup provider on timeout/429. |
| [Gold](challenges/gold.md) | about 2 hours | Build a unified LLM provider Adapter supporting OpenAI-compatible APIs + local Ollama with per-user token accounting in Postgres. |
