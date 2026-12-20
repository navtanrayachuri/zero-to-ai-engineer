# Week 4: Core Data Structures, Files & Big-O Intuition

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 3](../week-03-python-core-fundamentals-recursion/README.md) · [Week 5 →](../week-05-object-oriented-python-trees/README.md)

## What you'll learn

Dynamic arrays (list), tuples, hash tables (dict/set), stacks (list), queues (collections.deque), JSON/CSV I/O (pathlib), exception handling.

## Where DSA, design patterns and system design show up

- **DSA:** Big-O time & space complexity (O(1), O(n), O(n log n), O(n²)), hash collision intuition, two pointers, and sliding window patterns.
- **System Design:** Separation of Concerns (I/O vs. core logic).

## The picture

```mermaid
flowchart LR
  subgraph hash["dict / set lookup: O(1)"]
    k["key 'math'"] --> h["hash('math') picks a bucket"] --> v["bucket 3: 'math' → 120 min"]
  end
  subgraph scan["list search: O(n)"]
    q["is 'math' here?"] --> i0["item 0"] --> i1["item 1"] --> i2["..."] --> iN["item n-1"]
  end
  subgraph win["Sliding window of 7 days over the study log"]
    d1["Mon"] --- d2["Tue"] --- d3["Wed"] --- d4["Thu"] --- d5["Fri"] --- d6["Sat"] --- d7["Sun"] --- d8["Mon"]
    note["add the day entering, subtract the day leaving: O(1) per step"]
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
| [Bronze](challenges/bronze.md) | about 30 min | Parse a CSV of study logs using pathlib and summarize total minutes per subject into a JSON report. |
| [Silver](challenges/silver.md) | 60 to 90 min | Refactor an O(n²) duplicate-finder script into O(n) using sets/dicts, and implement a sliding-window calculator for the best 7-day study streak. |
| [Gold](challenges/gold.md) | about 2 hours | Add persistent JSON storage and graceful corruption recovery (atomic write-to-temp-then-rename pattern) to your ScholarStack flashcard CLI. |
