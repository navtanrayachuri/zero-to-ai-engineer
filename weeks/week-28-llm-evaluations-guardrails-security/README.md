# Week 28: LLM Evaluations, Guardrails & Security Architecture

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 27](../week-27-ai-agents-tool-calling/README.md) · [Week 29 →](../week-29-just-time-math-ml/README.md)

## What you'll learn

Golden eval datasets, deterministic metrics vs. LLM-as-a-judge, RAG metrics (faithfulness, context recall), prompt-injection & jailbreak defenses, PII redaction, Langfuse/OTel tracing.

## Where DSA, design patterns and system design show up

- **Design Patterns & System Design:** Chain of Responsibility (layered input/output guardrail pipeline), Fail-Open vs. Fail-Closed security policies, automated CI regression gates.

## The picture

```mermaid
flowchart LR
  n1["Guardrail pipeline"]
  subgraph s1["Automated LLM Eval Pipeline"]
  n2["Golden Dataset"]
  n3["Candidate RAG"]
  n2 --> n3
  n4["Judge"]
  n3 --> n4
  n5["Pass/Fail CI Gate"]
  n4 --> n5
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
| [Bronze](challenges/bronze.md) | about 30 min | Create a 25-question golden Q&A dataset computing citation presence and latency pass/fail rates. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement an LLM-as-a-judge scorer checking faithfulness/groundedness and fail CI if score regresses by >5%. |
| [Gold](challenges/gold.md) | about 2 hours | Build a pluggable guardrail chain (PII scrubber → prompt-injection detector → policy validator) with documented fail-closed rules and trace dashboards. |

## Phase capstone

This week finishes Phase 4. Ship **ScholarStack v0.4: a production RAG and tool-calling AI tutor with automated evaluation, guardrails, token/cost tracking and streaming endpoints.** Tag the release `v0.4.0` on GitHub.
