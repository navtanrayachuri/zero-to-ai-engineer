# Week 21: Multi-Instance & Multi-Region High Availability

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 20](../week-20-infrastructure-as-code-terraform/README.md) · [Week 22 →](../week-22-monitoring-observability-incident-response/README.md)

## What you'll learn

Horizontal scaling, load balancing, health checks & auto-scaling, Route 53 failover, DB read replicas, RPO/RTO targets.

## Where DSA, design patterns and system design show up

- **DSA & Distributed Systems:** Consistent Hashing ring algorithm (why naive hash(key) % N breaks when servers scale) + Quorums intuition.
- **Design Patterns & System Design:** CAP / PACELC Theorem, Circuit Breaker & Retry with Exponential Backoff + Jitter, Active-Passive vs. Active-Active, Sharding & Replication.

## The picture

```mermaid
flowchart LR
  subgraph s1["Multi-region architecture"]
  n1["Route 53"]
  n2["Region A Primary ↔ Region B Failover"]
  n1 --> n2
  end
  n3["Consistent Hashing ring"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Run 3 stateless FastAPI instances behind Nginx/Traefik locally and verify round-robin routing. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement a ConsistentHashRing class in Python (comparing key movement vs. modulo hashing when adding a node), and kill 1 API container mid-load-test to prove zero dropped requests. |
| [Gold](challenges/gold.md) | about 2 hours | Author a multi-region active-passive Terraform blueprint plus a disaster-recovery runbook stating concrete RPO/RTO targets and CAP trade-offs. |
