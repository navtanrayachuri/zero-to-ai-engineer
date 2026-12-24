<p align="center">
  <img src=".github/social-preview.png" alt="Zero to AI Engineer: a free 42-week path from your first terminal command to a fine-tuned, deployed LLM" width="820">
</p>

<h1 align="center">Zero to AI Engineer</h1>

<p align="center">
  <b>A free, open, 42-week path from your first terminal command to a fine-tuned, deployed and monitored AI system.</b><br>
  Python, data structures and algorithms, SQL, backend, testing, cloud, ML, GenAI and your own mini-LLM, one numbered week at a time.
</p>

<p align="center">
  <a href="https://github.com/navtanrayachuri/zero-to-ai-engineer/stargazers"><img src="https://img.shields.io/github/stars/navtanrayachuri/zero-to-ai-engineer?style=flat&logo=github&label=stars" alt="GitHub stars"></a>
  <a href="https://github.com/navtanrayachuri/zero-to-ai-engineer/actions/workflows/tests.yml"><img src="https://github.com/navtanrayachuri/zero-to-ai-engineer/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-MIT-blue" alt="Code license: MIT"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey" alt="Content license: CC BY 4.0"></a>
  <img src="https://img.shields.io/badge/cost-%240-brightgreen" alt="Cost: $0">
  <a href="https://github.com/navtanrayachuri/zero-to-ai-engineer/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22"><img src="https://img.shields.io/github/issues/navtanrayachuri/zero-to-ai-engineer/good%20first%20issue?color=7057ff&label=good%20first%20issues" alt="Good first issues"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-ff69b4" alt="PRs welcome"></a>
</p>

<p align="center">
  <a href="weeks/week-01-developer-environment-linux-cli/README.md"><b>Start Week 1</b></a> ·
  <a href="primer/python-basics.md">Never coded? Start with the primer</a> ·
  <a href="interactive/index.html">Interactive roadmap</a> ·
  <a href="ROADMAP.md">All 42 weeks</a> ·
  <a href="https://codespaces.new/navtanrayachuri/zero-to-ai-engineer">Open in Codespaces</a>
</p>

## Why this one

- **Free, with no signup and no paywall.** Everything runs on a laptop or free tiers: SQLite, DuckDB, Docker, LocalStack and free Colab or Kaggle GPUs.
- **Week-numbered, not date-bound.** About 8 to 10 hours a week. Move on when the week's Silver tests pass.
- **Auto-graded.** Each week has Bronze, Silver and Gold challenges, and `pytest` tells you when you've got it.
- **One real project all year.** You don't build 42 toy apps. You grow one AI study assistant, ScholarStack, from a CLI to your own fine-tuned LLM.
- **DSA, design patterns and system design where they're used**, not as separate courses you forget.
- **Built in public by a student.** Navtan, an incoming Penn State AI Engineering student, is working through it week by week, with his solutions and journal in this repository.

**Who it's for:** high-school seniors heading into CS, AI or data programs, college freshmen who want a head start, and self-taught beginners who want one plan instead of fifty tabs.

> If this saves you time, a star helps other students find it.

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
| [`interactive/`](interactive/index.html) | The interactive roadmap with Python lessons that run in the browser, plus the [Week 1 terminal dojo](interactive/week-01-terminal.html) |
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

Fixes, extra practice problems and new lessons for unfinished weeks are welcome. New here? Pick an issue labelled [`good first issue`](https://github.com/navtanrayachuri/zero-to-ai-engineer/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), then read [CONTRIBUTING.md](CONTRIBUTING.md). Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Star history

<a href="https://star-history.com/#navtanrayachuri/zero-to-ai-engineer&Date">
  <img src="https://api.star-history.com/svg?repos=navtanrayachuri/zero-to-ai-engineer&type=Date" alt="Star history chart" width="600">
</a>

## License

Code is under the [MIT License](LICENSE). Guides and written content are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): share and adapt them with credit.
