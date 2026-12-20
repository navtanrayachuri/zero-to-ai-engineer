# Week 18: Docker, Compose & CI/CD Pipelines

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 17](../week-17-load-stress-performance-engineering/README.md) · [Week 19 →](../week-19-aws-core-services-hands/README.md)

## What you'll learn

Images vs. containers, layers & caching, multi-stage Dockerfiles, non-root security, health checks, GitHub Actions (lint → test → build → scan → push).

## Where DSA, design patterns and system design show up

- **DSA & System Design:** Build/CI pipeline DAG scheduling; Immutable Infrastructure and 12-Factor App principles (config in env, stateless processes, logs as streams).

## The picture

```mermaid
flowchart LR
  subgraph s1["Multi-stage Docker build"]
  n1["Builder stage"]
  n2["Slim runtime image"]
  n1 --> n2
  end
  n3["GitHub Actions CI DAG"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Write a clean Dockerfile and .dockerignore for FastAPI, running as a non-root user with a /health check. |
| [Silver](challenges/silver.md) | 60 to 90 min | Shrink image size by >50% using multi-stage builds and wire up GitHub Actions running ruff, mypy, and pytest on every PR. |
| [Gold](challenges/gold.md) | about 2 hours | Add container vulnerability scanning (Trivy), immutable Git-SHA image tagging, and push to GitHub Container Registry (GHCR). |
