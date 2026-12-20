# Navtan's AI engineering head-start roadmap


Navtan goes from zero code to building and testing real programs, data structures, algorithms, SQL and a first machine learning model in 34 study weeks, at about 8 to 10 hours a week, before Penn State's fall 2027 semester.

Companion files: the [Phase 1 study guide](phases/phase-1-python-foundations/README.md) and the [interactive roadmap and lessons](interactive/index.html) (open it in a browser; it runs Python right on the page).

## Assumptions

The plan assumes Navtan starts as a beginner with about 8 to 10 hours a week. Change any line below and the pace can be stretched or compressed.

| Assumption | Value used | If different |
| --- | --- | --- |
| Starting level | Never written a real program | Has some coding: skip to Phase 1 week 5 after the Phase 1 checkpoint quiz |
| Time per week | 8 to 10 hours (about 1 hour on weekdays, 3 to 4 on weekends) | 5 hours: stretch each phase about 1.5x and drop Phase 6 |
| Start date | Monday, Dec 14, 2026 | Shift every week by the same amount |
| End date | Sunday, Aug 22, 2027, about when fall classes start |  |
| Weeks | 34 study weeks plus 2 flex weeks (May 3 to 16) for AP exams, finals and graduation |  |
| Language | Python 3 (the latest release from python.org) |  |
| Tools | VS Code editor, a GitHub account, and a paper notebook |  |

Why this order matches Penn State: the AI Engineering plan starts with CMPSC 131 (programming fundamentals) in the first fall and CMPSC 132 (data structures) in the first spring, then discrete math and algorithm courses in year two ([Penn State bulletin](https://bulletins.psu.edu/undergraduate/colleges/engineering/artificial-intelligence-engineering-bs)). Phases 1 to 4 cover the core of those first two programming courses before he arrives, so the first year becomes review instead of new ground.

## The six phases at a glance

```mermaid
flowchart TD
  P1["Phase 1 · Python foundations and logical thinking<br/>Weeks 1-8 · Dec 14 to Feb 7"]
  P2["Phase 2 · Intermediate Python and tools<br/>Weeks 9-13 · Feb 8 to Mar 14"]
  P3["Phase 3 · Data structures<br/>Weeks 14-20 · Mar 15 to May 2"]
  F["Flex · May 3 to 16 · AP exams and finals"]
  P4["Phase 4 · Algorithms<br/>Weeks 21-26 · May 17 to Jun 27"]
  P5["Phase 5 · Data management<br/>Weeks 27-31 · Jun 28 to Aug 1"]
  P6["Phase 6 · AI launchpad<br/>Weeks 32-34 · Aug 2 to Aug 22"]
  P1 --> P2 --> P3 --> F --> P4 --> P5 --> P6
```

Each phase builds on the one above it: Python first, then the tools to build bigger programs, then the data structures and algorithms that Penn State's CMPSC 132 and year-two courses rely on, then data and AI.

## Week-by-week plan

Each week has one topic, one practice set and one small thing to build. Tick the Done column as weeks finish; a week that slips simply pushes the rest back.

| Week | Dates | Phase | Topic | Build or practice | Done |
| --- | --- | --- | --- | --- | --- |
| 1 | Dec 14 to 20 | 1 Python foundations | Setup, print, variables, data types | "About me" program that prints a profile card |  |
| 2 | Dec 21 to 27 | 1 | Input, math operators, strings, f-strings | Tip and unit-converter calculator |  |
| 3 | Dec 28 to Jan 3 | 1 | Booleans, if/elif/else, truth tables | Grade calculator and leap-year checker |  |
| 4 | Jan 4 to 10 | 1 | Loops: while, for, range; trace tables | Number guessing game |  |
| 5 | Jan 11 to 17 | 1 | Functions, parameters, return, scope | A toolbox of 10 small functions |  |
| 6 | Jan 18 to 24 | 1 | Lists and tuples, indexing, slicing | Class marks analyzer (max, min, average) |  |
| 7 | Jan 25 to 31 | 1 | Dictionaries, sets, string methods | Word-frequency counter |  |
| 8 | Feb 1 to 7 | 1 | Problem-solving method and debugging | Phase 1 project: text adventure or quiz game; checkpoint quiz |  |
| 9 | Feb 8 to 14 | 2 Intermediate Python | Files, CSV, exceptions | Expense tracker that saves to a file |  |
| 10 | Feb 15 to 21 | 2 | Modules, packages, pip, virtual environments | Weather or quote fetcher using a library |  |
| 11 | Feb 22 to 28 | 2 | Classes and objects (OOP) | Bank account and student classes |  |
| 12 | Mar 1 to 7 | 2 | Comprehensions, lambdas, testing with pytest | Tests for the Phase 1 toolbox |  |
| 13 | Mar 8 to 14 | 2 | Git and GitHub, reading docs | Phase 2 project: command-line to-do app on GitHub |  |
| 14 | Mar 15 to 21 | 3 Data structures | Big-O thinking, arrays and dynamic lists | Time list operations and graph the results |  |
| 15 | Mar 22 to 28 | 3 | Linked lists | Build a linked list class from scratch |  |
| 16 | Mar 29 to Apr 4 | 3 | Stacks and queues | Bracket checker and print-queue simulator |  |
| 17 | Apr 5 to 11 | 3 | Hash tables (how dict works) | Build a tiny hash map |  |
| 18 | Apr 12 to 18 | 3 | Trees and binary search trees | BST insert, search, traversals |  |
| 19 | Apr 19 to 25 | 3 | Heaps and priority queues | Top-k scores leaderboard |  |
| 20 | Apr 26 to May 2 | 3 | Graphs: representation | Phase 3 project: friend-network explorer |  |
| Flex | May 3 to 16 |  | AP exams and finals | Light review only, 2 to 3 hours |  |
| 21 | May 17 to 23 | 4 Algorithms | Recursion | Factorial, Fibonacci, Tower of Hanoi |  |
| 22 | May 24 to 30 | 4 | Searching: linear and binary search | Binary search 5 ways |  |
| 23 | May 31 to Jun 6 | 4 | Sorting: bubble, selection, insertion, merge, quick | Sorting race visualizer |  |
| 24 | Jun 7 to 13 | 4 | Two pointers, sliding window, prefix sums | 10 practice problems |  |
| 25 | Jun 14 to 20 | 4 | Graph search: BFS and DFS | Maze solver |  |
| 26 | Jun 21 to 27 | 4 | Greedy and intro dynamic programming | Coin change, climbing stairs; Phase 4 checkpoint |  |
| 27 | Jun 28 to Jul 4 | 5 Data management | Data formats: CSV, JSON, APIs | Pull public data from an API into files |  |
| 28 | Jul 5 to 11 | 5 | SQL basics with SQLite | Query a school or movie database |  |
| 29 | Jul 12 to 18 | 5 | Database design: tables, keys, joins | Design a library database |  |
| 30 | Jul 19 to 25 | 5 | NumPy arrays and vectors | Grade statistics with NumPy |  |
| 31 | Jul 26 to Aug 1 | 5 | pandas: clean, filter, group, plot | Phase 5 project: analyze a real dataset |  |
| 32 | Aug 2 to 8 | 6 AI launchpad | Math for ML in code: vectors, mean, variance, slope | Fit a line by hand, then with NumPy |  |
| 33 | Aug 9 to 15 | 6 | First machine learning model with scikit-learn | Predict house prices or classify flowers |  |
| 34 | Aug 16 to 22 | 6 | Calling an AI model API; capstone | Capstone: a small AI study-helper app on GitHub |  |

## How each week runs

Every week follows the same five-step loop, so Navtan never wonders what to do next. Typing code by hand matters more than reading it.

| Day | Time | What to do |
| --- | --- | --- |
| Monday | 1 hour | Read the week's lesson in the study guide; type every example and run it |
| Tuesday | 1 hour | Predict-then-run drills: guess the output on paper first, then check |
| Wednesday | 1 hour | Practice problems, easiest first |
| Thursday | 1 hour | Harder problems; when stuck for 20 minutes, look at a hint, never the full answer |
| Saturday | 2 to 3 hours | Build the week's project |
| Sunday | 1 hour | Review: flashcards of the week's memory tricks, explain one idea out loud, fix last week's mistakes |

Four habits that make it stick:

1. **Predict, run, explain.** Before running code, write what it will print. A wrong guess is the most useful moment of the week.
2. **Teach it back.** Explaining a topic to a parent in two minutes, with no notes, proves he owns it (the Feynman technique).
3. **Spaced review.** Revisit each topic 1 day, 1 week and 1 month later. Five minutes of recall beats an hour of rereading.
4. **Use AI as a tutor, not a ghostwriter.** Ask an AI assistant to explain an error or give a hint; write every line of the solution himself. Penn State courses test exactly what he can do alone.

## Checkpoints

A phase is done when Navtan can do its checkpoint without notes. If not, repeat its weakest week before moving on.

| Phase | Weeks | Checkpoint: he can... |
| --- | --- | --- |
| 1 Python foundations and logical thinking | 1 to 8 | Write a 50 to 100 line program from a plain-English description, using loops, functions, lists and dictionaries; score 80% on the Phase 1 quiz |
| 2 Intermediate Python and tools | 9 to 13 | Build a small app with classes, file saving and error handling, test it with pytest and publish it to GitHub |
| 3 Data structures | 14 to 20 | Implement a linked list, stack, queue, hash map and BST from scratch, and say the Big-O of each operation |
| 4 Algorithms | 21 to 26 | Solve 30 easy and 10 medium practice problems; explain merge sort, binary search and BFS on a whiteboard |
| 5 Data management | 27 to 31 | Design a 3-table database, write joins and group-by queries, and clean and chart a real dataset with pandas |
| 6 AI launchpad | 32 to 34 | Train and evaluate a scikit-learn model and ship a capstone app that calls an AI model API |

## Free resources

The study guides in this project are the main path; these free resources back them up.

| Phase | Resource | Use it for |
| --- | --- | --- |
| 1 and 2 | [Official Python tutorial](https://docs.python.org/3/tutorial/) | The reference for every language feature |
| 1 and 2 | [Harvard CS50's Introduction to Programming with Python (CS50P)](https://cs50.harvard.edu/python/) | Video lectures and graded problem sets that match Phases 1 and 2 |
| 1 | [Python Tutor](https://pythontutor.com/) | Watching code run step by step, with boxes and arrows for variables |
| 2 | [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) | Real-life projects with files and libraries |
| 3 and 4 | [VisuAlgo](https://visualgo.net/) | Animated data structures and sorting |
| 3 and 4 | [LeetCode](https://leetcode.com/) easy problems | Interview-style practice from week 20 onward |
| 5 | [SQLBolt](https://sqlbolt.com/) | Interactive SQL lessons |
| 5 and 6 | [Kaggle Learn](https://www.kaggle.com/learn) | Short pandas and intro machine learning courses |

### Sources

- [Penn State Artificial Intelligence Engineering B.S., suggested academic plan](https://bulletins.psu.edu/undergraduate/colleges/engineering/artificial-intelligence-engineering-bs)
