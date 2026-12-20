# Week 22: Monitoring, Observability & Incident Response

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 21](../week-21-multi-instance-multi-region/README.md) · [Week 23 →](../week-23-ai-fundamentals-tokenization/README.md)

## What you'll learn

Logs/Metrics/Traces, structured JSON logs + correlation IDs, Prometheus & Grafana, OpenTelemetry tracing, Alertmanager, blameless postmortems.

## Where DSA, design patterns and system design show up

- **DSA:** Probabilistic streaming sketches (HyperLogLog / Reservoir Sampling intuition for counting millions of unique users/latencies in bounded RAM).
- **System Design:** The 4 Golden Signals (Latency, Traffic, Errors, Saturation), SLIs / SLOs / Error Budgets, and Graceful Degradation.

## The picture

```mermaid
flowchart LR
  subgraph s1["Observability pipeline"]
  n1["FastAPI + OTel"]
  n2["Prometheus/Loki/Tempo"]
  n1 --> n2
  n3["Grafana"]
  n2 --> n3
  n4["Alertmanager"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Emit structured JSON logs with a unique request_id on every API call and expose a /metrics endpoint. |
| [Silver](challenges/silver.md) | 60 to 90 min | Add Prometheus + Grafana to Docker Compose with a dashboard plotting the 4 Golden Signals and DB pool usage. |
| [Gold](challenges/gold.md) | about 2 hours | Wire up distributed tracing across API → Redis → DB, trigger a synthetic SLO burn-rate alert, and write a blameless postmortem. |

## Phase capstone

This week finishes Phase 3. Ship **ScholarStack v0.3: CI/CD-tested, Dockerized, load-tested, deployed to multi-instance/multi-region AWS (or simulated locally with Terraform + LocalStack), with live dashboards and alerts.** Tag the release `v0.3.0` on GitHub.
