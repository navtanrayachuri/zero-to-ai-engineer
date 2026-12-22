# Contributing

Thanks for helping other students get a head start. You don't need to be an expert: many of the most useful contributions are small.

## Good first contributions

Look for issues labelled [`good first issue`](https://github.com/navtanrayachuri/zero-to-ai-engineer/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22). Typical ones:

- **Fix a typo, a broken link or a confusing sentence.** One-line pull requests are welcome.
- **Add a practice problem** to a week's `challenges/` with its expected output.
- **Write `lesson.py` for a week that doesn't have one yet.** Weeks 1 to 4 show the style.
- **Add tests** for a week's Bronze or Silver challenge, following Week 3's `tests/` pattern.
- **Report where you got stuck.** If a week took you far longer than 10 hours, open an issue and say where. That helps as much as code.

## How to send a change

1. Fork the repository and create a branch, for example `fix/week-03-typo`.
2. Make your change. If you touched Python, run `pytest` from the repository root.
3. Open a pull request and fill in the short template.

No local setup? Click **Code → Codespaces → Create codespace** and you get a ready Python environment in the browser.

## Style

- **Follow the weekly folder formula** in [ROADMAP.md](ROADMAP.md#how-every-week-is-laid-out). Tests load the learner's code from `solution/` and skip cleanly when it is missing (see Week 3's `tests/` for the pattern).
- **Plain words, short sentences**, one diagram per week, and code that runs with the zero-cost default stack.
- **Commit messages** follow [Conventional Commits](https://www.conventionalcommits.org/), for example `feat(week-05): add lesson.py`.

## Ground rules

- **Personal work** in `journal/` and `weeks/*/solution/` belongs to the repository owner. Fork the repository for your own.
- Everyone taking part follows the [Code of Conduct](CODE_OF_CONDUCT.md).
