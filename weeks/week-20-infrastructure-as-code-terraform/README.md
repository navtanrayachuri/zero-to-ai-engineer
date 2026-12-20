# Week 20: Infrastructure as Code (Terraform) & Deployment Strategies

Phase 3 · Testing, Cloud, Multi-Region & Production System Design · about 8 to 10 hours

[← Week 19](../week-19-aws-core-services-hands/README.md) · [Week 21 →](../week-21-multi-instance-multi-region/README.md)

## What you'll learn

Declarative IaC, Terraform providers/resources/variables/state, remote state locking, ECS/Fargate (or EC2 Auto Scaling), rolling vs. blue/green vs. canary deployments.

## Where DSA, design patterns and system design show up

- **System Design:** Declarative Reconciliation, Idempotent Convergence, and zero-downtime Expand-and-Contract database migrations.

## The picture

```mermaid
flowchart LR
  n1["Blue/Green traffic switch at the load balancer"]
  n2["Terraform plan"]
  n3["apply state convergence loop"]
  n2 --> n3
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Author a Terraform module provisioning an S3 bucket and SQS queue against LocalStack (plan + apply + destroy). |
| [Silver](challenges/silver.md) | 60 to 90 min | Deploy ScholarStack v0.3 behind a load balancer with rolling updates and automated rollback on health-check failure. |
| [Gold](challenges/gold.md) | about 2 hours | Design a reusable Terraform staging/prod layout and write out a zero-downtime expand-and-contract migration for renaming a live column. |
