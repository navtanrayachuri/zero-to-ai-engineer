# Week 13: API Security, Auth & Defense-in-Depth

Phase 2 · Databases, Big Data & Backend System Design · about 8 to 10 hours

[← Week 12](../week-12-fastapi-fundamentals-api-design/README.md) · [Week 14 →](../week-14-caching-queues-rate-limiting/README.md)

## What you'll learn

Password hashing (argon2/bcrypt), JWT access/refresh tokens, OAuth2 Bearer flow, RBAC, CORS, secrets management (.env).

## Where DSA, design patterns and system design show up

- **Design Patterns:** Middleware / Interceptor pattern (auth, request logging, security headers).
- **System Design:** Defense-in-Depth, Least Privilege, Idempotency Keys (safe retries without duplicate records).

## The picture

```mermaid
flowchart LR
  subgraph s1["JWT authentication sequence diagram"]
  n1["Login"]
  n2["Verify hash"]
  n1 --> n2
  n3["Sign token"]
  n2 --> n3
  n4["Bearer header"]
  n3 --> n4
  n5["Middleware check"]
  n4 --> n5
  n6["Protected route"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Add user registration/login with hashed passwords and protect /decks behind a get_current_user dependency. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement access + refresh token rotation and strict ownership checks so User A gets 403/404 when requesting User B's decks. |
| [Gold](challenges/gold.md) | about 2 hours | Add idempotency-key support (Idempotency-Key header) for review-event writes so retrying a timed-out request never double-counts a review. |
