# Week 27: AI Agents, Tool Calling & Stateful Graphs

Phase 4 · Applied AI & GenAI System Design · about 8 to 10 hours

[← Week 26](../week-26-retrieval-augmented-generation-rag/README.md) · [Week 28 →](../week-28-llm-evaluations-guardrails-security/README.md)

## What you'll learn

Function/tool calling schemas, ReAct loop, stateful workflows vs. open-ended agents, short-term vs. long-term memory, MCP intuition, loop/cost caps.

## Where DSA, design patterns and system design show up

- **DSA:** Finite State Machines (FSM) and Cyclic Graph Traversal with visited/step limits (preventing infinite agent loops).
- **Design Patterns & System Design:** Command Pattern (encapsulating tool calls for audit/approval/undo), Sandboxing, and Bounded Autonomy.

## The picture

```mermaid
flowchart LR
  subgraph s1["Stateful agent graph"]
  n1["Plan"]
  n2["Execute Tool Command"]
  n1 --> n2
  n3["Observe"]
  n2 --> n3
  n4["Check Approval Gate"]
  n3 --> n4
  n5["Respond / Stop at Max Steps"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Give your LLM tutor 2 deterministic tools (search_decks, get_study_streak) and execute tool calls safely in Python. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build a multi-step quiz-coach state machine capped at 5 steps that diagnoses weak topics, pulls notes, and generates a quiz. |
| [Gold](challenges/gold.md) | about 2 hours | Wrap mutating tools (delete_deck, reset_progress) in the Command pattern with human-in-the-loop approval and full inspectable step traces. |
