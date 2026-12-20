# Zero to AI Engineer

A free, open, **42-week** path from a first terminal command to a fine-tuned, deployed and monitored AI system, built for curious high-school seniors and self-taught beginners.

It started as one student's head start: Navtan, an incoming Penn State Artificial Intelligence Engineering student, is working through it in public. This repository holds the plan, the weekly lessons and challenges, his solutions and his learning journal. Fork it and follow it yourself, at your own pace.

## One project, built all year

Every week adds a piece to **ScholarStack**, an AI study assistant:

```mermaid
flowchart LR
  v01["v0.1 · Week 8<br/>Python CLI flashcards"] --> v02["v0.2 · Week 14<br/>FastAPI + Postgres + Redis"] --> v03["v0.3 · Week 22<br/>Tested, Dockerized, cloud"] --> v04["v0.4 · Week 28<br/>RAG tutor + agent + evals"] --> v05["v0.5 · Week 35<br/>ML + PyTorch models"] --> v10["v1.0 · Week 42<br/>Fine-tuned mini-LLM"]
```

| Phase | Weeks | Focus |
| --- | --- | --- |
| 1 | 1 to 8 | Foundations, DSA and modern Python |
| 2 | 9 to 14 | Databases, big data and backend system design |
| 3 | 15 to 22 | Testing, cloud, multi-region and production system design |
| 4 | 23 to 28 | Applied AI and GenAI system design |
| 5 | 29 to 35 | Math, classical ML and deep learning |
| 6 | 36 to 42 | Building, fine-tuning and scaling custom AI/ML models |

Week-by-week topics are in [ROADMAP.md](ROADMAP.md); the full syllabus is in [SYLLABUS.md](SYLLABUS.md).

## What's in this repository

| Path | What it holds |
| --- | --- |
| [`ROADMAP.md`](ROADMAP.md) | The plan: phases, a table of all 42 weeks, the weekly routine |
| [`SYLLABUS.md`](SYLLABUS.md) | Every week's topics, DSA, patterns, diagram and challenges, plus the cross-cutting index |
| [`weeks/`](weeks/) | One folder per week: `README.md`, `diagram.mmd`, `lesson.py`, `challenges/` (Bronze, Silver, Gold), `tests/`, `solution/` |
| [`primer/`](primer/python-basics.md) | A from-zero Python primer for complete beginners, to use alongside Weeks 1 to 3 |
| [`interactive/`](interactive/index.html) | A single-page interactive roadmap with Python lessons that run in the browser |
| [`journal/`](journal/README.md) | The daily learning journal |
| [`PROGRESS.md`](PROGRESS.md) | Bronze, Silver and Gold checkboxes for every week |

## How to use it for yourself

1. Fork this repository and clone your fork.
2. Clear out `journal/` entries and `solution/` folders so they are yours.
3. Each week: read the week's `README.md`, run `lesson.py`, then do Bronze, Silver and Gold.
4. Put your code in that week's `solution/` folder and run `pytest` until Silver is green.
5. Write a short journal entry ([template](journal/TEMPLATE.md)), tick `PROGRESS.md`, and push.

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install pytest
pytest                                               # runs every week's tests; unfinished weeks are skipped
```

GitHub Actions runs the same tests on every push, plus a check that every week folder follows the standard layout.

## Status

Weeks 1 to 4 have full lessons, diagrams, guided challenges and test suites. Every other week has its README, diagram and challenge briefs; lessons and tests are being added week by week.

## Ground rules that make it work

- **Type every example yourself.** Copy-paste skips the part that builds memory.
- **Predict, then run.** Write down what code will print before you run it.
- **Stuck for 20 minutes? Ask for a hint, not the answer.** That includes AI assistants.
- **Commit something every study day**, even a short journal entry.

## Contributing

Fixes, extra practice problems and new lessons for unfinished weeks are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code is under the [MIT License](LICENSE). Guides and written content are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): share and adapt them with credit.
