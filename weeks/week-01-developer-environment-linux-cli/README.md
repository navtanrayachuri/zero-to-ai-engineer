# Week 1: Developer Environment, Linux CLI & How the Web Works

Phase 1 · Foundations, DSA & Modern Python · about 8 to 10 hours

[← Roadmap](../../ROADMAP.md) · [Week 2 →](../week-02-git-github-collaborative-workflows/README.md)

## What you'll learn

Terminal navigation (ls, cd, grep, pipes, permissions), VS Code setup, uv/virtual environments, Python installation, HTTP/DNS/request-response intuition.

Start with the cheat sheet: [**The 25 basic terminal commands**](cli-commands.md) for Windows, Linux and macOS, with memory tricks, a practice drill and a self-check.

▶ **Practise them interactively:** the [Terminal dojo](https://navtanrayachuri.github.io/zero-to-ai-engineer/week-01-terminal.html) is a pretend laptop in your browser, with 22 guided missions, flashcards and Windows and Linux/macOS modes. The source is [`interactive/week-01-terminal.html`](../../interactive/week-01-terminal.html), and you can also download it and open it straight from your computer.

## Where DSA, design patterns and system design show up

- **System Design:** Client-server model, latency vs. throughput intuition, environment isolation.

## The picture

```mermaid
flowchart LR
  subgraph req["One web request"]
    you["You type a URL in the browser or run curl"] --> dns["DNS: name to IP address"]
    dns --> srv["Server receives the HTTP request"]
    srv --> fs["Server reads files or a database"]
    fs --> resp["HTTP response: status + body"]
    resp --> you
  end
  subgraph venv["Your laptop: isolated environments"]
    sys["System Python"] -.-> a[".venv for project A<br/>its own packages"]
    sys -.-> b[".venv for project B<br/>its own packages"]
  end
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. Work through [the 25 basic terminal commands](cli-commands.md) in a real terminal. Every later week assumes you know them.
1. Run the walkthrough: `python lesson.py` from this folder. Read the comments as you go.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Silver is checked automatically: put your code in `solution/` and run `pytest` from this folder.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Create a project folder tree from the terminal and run a Python script inside an isolated virtual environment that prints system info. |
| [Silver](challenges/silver.md) | 60 to 90 min | Write a Bash + Python setup checker script that verifies Python version, virtual env activation, and folder structure with exit codes. |
| [Gold](challenges/gold.md) | about 2 hours | Build an automated doctor.py CLI tool that audits a learner's laptop setup and outputs a color-coded readiness report. |
