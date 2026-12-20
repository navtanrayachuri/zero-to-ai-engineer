# Week 12: FastAPI Fundamentals & API Design Principles

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 11](../week-11-data-engineering-pandas-duckdb/README.md) · [Week 13 →](../week-13-api-security-auth-defense/README.md)

## What you'll learn

RESTful resource design, HTTP verbs/status codes, FastAPI routing, Pydantic v2 validation, OpenAPI/Swagger docs.

## Where DSA, design patterns and system design show up

- **Design Patterns:** Dependency Injection (IoC) via Depends() and Data Transfer Object (DTO) via Pydantic schemas.
- **System Design:** Stateless API design, API versioning (/v1/), offset vs. cursor pagination trade-offs, backward compatibility.

## The picture

```mermaid
flowchart LR
  subgraph s1["FastAPI request lifecycle"]
  n1["Client"]
  n2["ASGI/Uvicorn"]
  n1 --> n2
  n3["Pydantic DTO"]
  n2 --> n3
  n4["DI Container"]
  n3 --> n4
  n5["Route"]
  n4 --> n5
  n6["DB"]
  n5 --> n6
  n7["JSON Response"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Build CRUD endpoints for /v1/decks and /v1/cards with strict Pydantic v2 validation and clean 404/422 errors. |
| [Silver](challenges/silver.md) | 60 to 90 min | Add cursor-based pagination (explain why OFFSET 100000 slows down), search/filter query params, and standardized error envelopes. |
| [Gold](challenges/gold.md) | about 2 hours | Expose ScholarStack v0.2 REST endpoints importing/exporting Markdown decks with full OpenAPI examples and interactive docs. |
