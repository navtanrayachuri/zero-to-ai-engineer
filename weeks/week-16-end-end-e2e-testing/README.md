# Week 16: End-to-End (E2E) Testing & API Workflows

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 15](../week-15-unit-integration-testing-pytest/README.md) · [Week 17 →](../week-17-load-stress-performance-engineering/README.md)

## What you'll learn

Black-box E2E journeys, Playwright/API flow testing, test data seeding & teardown, flaky-test elimination, post-deploy smoke tests.

## Where DSA, design patterns and system design show up

- **Design Patterns:** Page Object Model (POM) / modular workflow helpers so UI/API changes only update one place.

## The picture

```mermaid
flowchart LR
  subgraph s1["Full E2E critical path sequence"]
  n1["Sign up"]
  n2["Create deck"]
  n1 --> n2
  n3["Add card"]
  n2 --> n3
  n4["Study review"]
  n3 --> n4
  n5["Verify analytics"]
  n4 --> n5
  n6["Delete account"]
  n5 --> n6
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
| [Bronze](challenges/bronze.md) | about 30 min | Write an automated E2E script covering the happy-path signup-to-review flow against a live Docker Compose stack. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build negative-path E2E tests (expired token, invalid CSV, duplicate email, rate limit triggered) running in CI. |
| [Gold](challenges/gold.md) | about 2 hours | Refactor tests using a Page/Workflow Object layer and run them as a reusable smoke-test suite targeting staging or prod. |
