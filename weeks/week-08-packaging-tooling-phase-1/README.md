# Week 8: Packaging, Tooling & Phase 1 Capstone

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 7](../week-07-concurrency-asyncio-task-graphs/README.md) · [Week 9 →](../week-09-sql-mastery-b-trees/README.md)

## What you'll learn

pyproject.toml, ruff (linting/formatting), typer CLIs, structured logging, publishing to TestPyPI, reading tracebacks systematically.

## Where DSA, design patterns and system design show up

- **Design Patterns:** Facade pattern (exposing one clean CLI/SDK API over multiple internal modules).

## The picture

```mermaid
flowchart LR
  src["src/scholarstack<br/>source code"] --> lint["ruff<br/>lint + format"] --> types["mypy<br/>type check"] --> test["pytest<br/>tests"] --> build["uv build<br/>wheel"] --> cli["uv tool install<br/>scholarstack CLI"] --> pub["TestPyPI<br/>v0.1.0"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Replace all print() calls in a module with structured logging and configure a pyproject.toml with ruff. |
| [Silver](challenges/silver.md) | 60 to 90 min | Wrap ScholarStack internals behind a clean Facade and package it as a src/-layout CLI installable via uv tool install .. |
| [Gold](challenges/gold.md) | about 2 hours | Add rich terminal tables, shell completion, and publish ScholarStack v0.1 to TestPyPI with a clean release tag (v0.1.0). |

## Phase capstone

This week finishes Phase 1. Ship **CLI ScholarStack v0.1: a flashcard and study-log manager, packaged and installable via uv/pip.** Tag the release `v0.1.0` on GitHub.
