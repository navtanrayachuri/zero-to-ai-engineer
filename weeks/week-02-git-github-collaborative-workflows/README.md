# Week 2: Git, GitHub & Collaborative Workflows

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 1](../week-01-developer-environment-linux-cli/README.md) · [Week 3 →](../week-03-python-core-fundamentals-recursion/README.md)

## What you'll learn

init, add, commit, status, diff, branching, merging, resolving merge conflicts, Pull Requests, .gitignore, Conventional Commits.

## Where DSA, design patterns and system design show up

- **DSA:** Directed Acyclic Graph (DAG) intuition — every commit points to its parent commit(s).

## The picture

```mermaid
flowchart LR
  subgraph trees["The three trees, plus the remote"]
    wd["Working directory<br/>files you edit"] -- "git add" --> st["Staging area<br/>next snapshot"]
    st -- "git commit" --> lr["Local repo<br/>history"]
    lr -- "git push" --> gh["GitHub remote"]
    gh -- "git pull" --> wd
  end
  subgraph dag["Commits form a DAG: each points to its parent"]
    c1((c1)) --> c2((c2)) --> c3((c3))
    c2 --> f1((f1)) --> f2((f2))
    c3 --> m((merge))
    f2 --> m
  end
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. Run the walkthrough first: `python lesson.py` from this folder. Read the comments as you go.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Initialize a repo, make 3 structured commits, create a branch, and open/merge a PR to yourself. |
| [Silver](challenges/silver.md) | 60 to 90 min | Intentionally trigger and cleanly resolve a merge conflict across two feature branches modifying the same README table. |
| [Gold](challenges/gold.md) | about 2 hours | Fork a practice repo, add a .github/PULL_REQUEST_TEMPLATE.md, write a clear PR description, and squash-merge a multi-commit feature. |
