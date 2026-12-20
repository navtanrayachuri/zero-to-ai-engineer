# Week 19: AWS Core Services (Hands-On with LocalStack First)

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 18](../week-18-docker-compose-ci-cd/README.md) · [Week 20 →](../week-20-infrastructure-as-code-terraform/README.md)

## What you'll learn

IAM least privilege, VPC basics (subnets, security groups, NAT), S3 (presigned URLs), RDS (Postgres), SQS (queues + DLQ), Secrets Manager, CloudWatch.

## Where DSA, design patterns and system design show up

- **Design Patterns & System Design:** Dead-Letter Queue (DLQ) & Sidecar patterns, Blast-Radius Isolation, and eliminating Single Points of Failure (SPOFs).

## The picture

```mermaid
flowchart LR
  n1["AWS VPC architecture showing public ALB subnet, private app subnet, and isolated DB subnet"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Connect FastAPI to S3 (via LocalStack) to upload/download deck attachments using presigned URLs. |
| [Silver](challenges/silver.md) | 60 to 90 min | Move DB credentials to Secrets Manager and route async imports through SQS with a DLQ retry policy. |
| [Gold](challenges/gold.md) | about 2 hours | Author a least-privilege IAM policy JSON audited to contain zero wildcard (*) actions/resources, plus a monthly AWS cost-estimate breakdown. |
