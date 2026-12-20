# Week 15: Unit & Integration Testing with pytest

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 14](../week-14-caching-queues-rate-limiting/README.md) · [Week 16 →](../week-16-end-end-e2e-testing/README.md)

## What you'll learn

AAA pattern (Arrange-Act-Assert), fixtures, parametrize, coverage reports, ephemeral Postgres/Redis containers (testcontainers).

## Where DSA, design patterns and system design show up

- **Design Patterns:** Test Doubles (Dummy, Stub, Fake, Mock, Spy) and Builder pattern for readable test data factories.

## The picture

```mermaid
flowchart LR
  subgraph s1["The Testing Pyramid"]
  n1["fast unit tests"]
  n2["integration tests"]
  n1 --> n2
  n3["targeted E2E tests"]
  n2 --> n3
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
| [Bronze](challenges/bronze.md) | about 30 min | Write 15 parameterized unit tests covering flashcard scheduling edge cases with >85% coverage. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build a FastAPI integration test suite using httpx.AsyncClient and an ephemeral test database rolled back between tests. |
| [Gold](challenges/gold.md) | about 2 hours | Write a fluent CardBuilder test factory and contract tests enforcing a minimum 85% coverage gate in pytest. |
