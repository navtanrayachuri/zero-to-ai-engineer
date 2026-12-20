# Week 5: Object-Oriented Python, Trees/Heaps & Classic Design Patterns

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Week 4](../week-04-core-data-structures-files/README.md) · [Week 6 →](../week-06-modern-python-typing-tries/README.md)

## What you'll learn

Classes, __init__, @dataclass, dunder methods (__repr__, __eq__, __lt__), inheritance vs. composition, abstract base classes (abc), SOLID principles.

## Where DSA, design patterns and system design show up

- **DSA:** Binary Trees, Binary Search Trees intuition, and Min-Heaps / Priority Queues (heapq) for always fetching the next-due flashcard in O(log n).
- **Design Patterns:** Strategy (swappable schedulers), Factory (creating cards by type), and Repository (abstracting storage).

## The picture

```mermaid
classDiagram
  class Card {
    +str front
    +str back
    +datetime due
    +__lt__(other)
  }
  class Scheduler {
    <<abstract>>
    +next_card() Card
  }
  class RandomScheduler
  class MinHeapDueScheduler {
    -list heap
  }
  class CardRepository {
    <<abstract>>
    +save(card)
    +all() list
  }
  class JsonCardRepository
  Scheduler <|-- RandomScheduler : inheritance
  Scheduler <|-- MinHeapDueScheduler : inheritance
  CardRepository <|-- JsonCardRepository : inheritance
  MinHeapDueScheduler o-- Card : composition (holds cards)
  class CardFactory {
    +create(kind, data) Card
  }
  CardFactory ..> Card : creates
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Convert raw flashcard dictionaries into validated @dataclass objects and rank due cards with heapq. |
| [Silver](challenges/silver.md) | 60 to 90 min | Implement a pluggable Scheduler interface (Strategy pattern: RandomScheduler vs. MinHeapDueScheduler) and a CardFactory. |
| [Gold](challenges/gold.md) | about 2 hours | Build ScholarStack v0.1 supporting multiple decks, tags, Markdown export, and clean Repository abstraction so storage can swap from JSON to SQL later. |
