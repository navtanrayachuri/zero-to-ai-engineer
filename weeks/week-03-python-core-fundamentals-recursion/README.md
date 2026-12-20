# Week 3: Python Core Fundamentals & Recursion

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 2](../week-02-git-github-collaborative-workflows/README.md) · [Week 4 →](../week-04-core-data-structures-files/README.md)

## What you'll learn

Variables, types (int, float, str, bool, None), conditionals, loops (for, while), f-strings, functions, scope, docstrings, debugging with breakpoints.

New to Python? Read the [Python basics primer](../../primer/python-basics.md) alongside this week. It covers variables, input, decisions, loops, functions, lists and dictionaries with diagrams, memory tricks and a quiz.

## Where DSA, design patterns and system design show up

- **DSA:** Call stack mechanics, recursion vs. iteration, base cases, and stack overflow intuition.

## The picture

```mermaid
flowchart TB
  subgraph stack["Call stack for factorial(3): frames pile up, then unwind"]
    g["global frame: result = factorial(3)"]
    f3["factorial(n=3) waits for factorial(2)"]
    f2["factorial(n=2) waits for factorial(1)"]
    f1["factorial(n=1) base case: returns 1"]
    g --> f3 --> f2 --> f1
    f1 -. "returns 1" .-> f2
    f2 -. "returns 2 × 1 = 2" .-> f3
    f3 -. "returns 3 × 2 = 6" .-> g
  end
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. Run the walkthrough first: `python lesson.py` from this folder. Read the comments as you go.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Silver is checked automatically: put your code in `solution/` and run `pytest` from this folder.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Implement unit converters and a quiz grader function passing 10 pre-written assertions. |
| [Silver](challenges/silver.md) | 60 to 90 min | Build a command-line Pomodoro & study session timer that validates user input and calculates daily study streaks. |
| [Gold](challenges/gold.md) | about 2 hours | Build a text-based flashcard trainer that uses a simple recursive folder/topic walker to load nested study decks. |
