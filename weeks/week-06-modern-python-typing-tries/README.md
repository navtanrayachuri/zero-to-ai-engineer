# Week 6: Modern Python — Typing, Tries & Behavioral Patterns

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 5](../week-05-object-oriented-python-trees/README.md) · [Week 7 →](../week-07-concurrency-asyncio-task-graphs/README.md)

## What you'll learn

Static typing (mypy/pyright), Optional, Union, TypedDict, Protocol, closures, decorators, iterators & generators (yield), memory efficiency.

## Where DSA, design patterns and system design show up

- **DSA:** Trie (Prefix Tree) for instant autocomplete search across card tags and deck titles.
- **Design Patterns:** Decorator (@timer, @retry), Iterator (lazy generators), and Chain of Responsibility (composable text-processing pipeline).

## The picture

```mermaid
flowchart LR
  subgraph deco["@timer decorator: a wrapper around your function"]
    call["call study()"] --> wrap["wrapper: start clock"] --> fn["original study() runs"] --> stop["wrapper: stop clock, log time"] --> ret["return result"]
  end
  subgraph trie["Trie prefix search: typing 'pyt'"]
    root(("root")) --> p(("p")) --> y(("y")) --> t(("t")) --> h(("h")) --> o(("o")) --> n(("n: 'python'"))
    t --> o2(("o")) --> r(("r")) --> c(("c")) --> hh(("h: 'pytorch'"))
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
| [Bronze](challenges/bronze.md) | about 30 min | Add full type annotations to a legacy untyped module until mypy --strict passes with zero errors. |
| [Silver](challenges/silver.md) | 60 to 90 min | Write a @retry(max_attempts, backoff) decorator and a generator streaming a 100 MB simulated log file without loading it into RAM. |
| [Gold](challenges/gold.md) | about 2 hours | Implement a typed Trie index for instant flashcard tag autocomplete plus a lazy generator pipeline (tokenize → clean → deduplicate → batch). |
