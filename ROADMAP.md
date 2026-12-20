# Zero to AI Engineer: 42-week roadmap

Forty-two self-paced weeks take a curious beginner from a first terminal command to a fine-tuned, deployed and monitored AI system. Every week adds a piece to one flagship project, **ScholarStack**, an AI study assistant that starts as a Python command-line tool in Week 1 and ends as a full LLM application in Week 42.

## At a glance

| Assumption | Value |
| --- | --- |
| Who it is for | Curious 12th graders and self-taught beginners |
| Prerequisites | Basic high-school algebra and a laptop |
| Pace | 42 numbered weeks, about 8 to 10 hours each, no fixed calendar dates: move on when a week's Silver challenge passes |
| Cost | Zero by default: local Docker, SQLite and DuckDB, LocalStack to simulate AWS, free Google Colab and Kaggle GPUs |
| Language | Python 3 |

Data structures and algorithms, software design patterns and system design are not separate courses here. Each one appears in the week where engineers actually use it; the [cross-cutting index](SYLLABUS.md#cross-cutting-index) lists where.

## The six phases

```mermaid
flowchart TD
  P1["Phase 1 · Foundations, DSA & Modern Python<br/>Weeks 1 to 8 · ScholarStack v0.1"]
  P2["Phase 2 · Databases, Big Data & Backend System Design<br/>Weeks 9 to 14 · ScholarStack v0.2"]
  P3["Phase 3 · Testing, Cloud, Multi-Region & Production System Design<br/>Weeks 15 to 22 · ScholarStack v0.3"]
  P4["Phase 4 · Applied AI & GenAI System Design<br/>Weeks 23 to 28 · ScholarStack v0.4"]
  P5["Phase 5 · Math, Classical ML & Deep Learning<br/>Weeks 29 to 35 · ScholarStack v0.5"]
  P6["Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models<br/>Weeks 36 to 42 · ScholarStack v1.0"]
  P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

| Phase | Weeks | Capstone you ship |
| --- | --- | --- |
| 1 · Foundations, DSA & Modern Python | 1 to 8 | CLI ScholarStack v0.1: a flashcard and study-log manager, packaged and installable via uv/pip. |
| 2 · Databases, Big Data & Backend System Design | 9 to 14 | ScholarStack v0.2: a containerized FastAPI backend with PostgreSQL, Redis caching and a PySpark analytics pipeline. |
| 3 · Testing, Cloud, Multi-Region & Production System Design | 15 to 22 | ScholarStack v0.3: CI/CD-tested, Dockerized, load-tested, deployed to multi-instance/multi-region AWS (or simulated locally with Terraform + LocalStack), with live dashboards and alerts. |
| 4 · Applied AI & GenAI System Design | 23 to 28 | ScholarStack v0.4: a production RAG and tool-calling AI tutor with automated evaluation, guardrails, token/cost tracking and streaming endpoints. |
| 5 · Math, Classical ML & Deep Learning | 29 to 35 | ScholarStack v0.5: a trained, tracked, served and drift-monitored model predicting flashcard recall probability (forgetting curve), plus a PyTorch neural model. |
| 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models | 36 to 42 | ScholarStack v1.0: your own trained and fine-tuned mini-LLM behind a fast quantized inference server, benchmarked against commercial APIs, and documented as a full system design portfolio piece. |

## Week by week

Each week links to its folder: lesson, diagram, Bronze, Silver and Gold challenges, and tests.

### Phase 1: Foundations, DSA & Modern Python

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 1 | [Developer Environment, Linux CLI & How the Web Works](weeks/week-01-developer-environment-linux-cli/README.md) | Client-server model, latency vs. throughput intuition, environment isolation. |
| 2 | [Git, GitHub & Collaborative Workflows](weeks/week-02-git-github-collaborative-workflows/README.md) | Directed Acyclic Graph |
| 3 | [Python Core Fundamentals & Recursion](weeks/week-03-python-core-fundamentals-recursion/README.md) | Call stack mechanics, recursion vs. iteration, base cases, and stack overflow intuition. |
| 4 | [Core Data Structures, Files & Big-O Intuition](weeks/week-04-core-data-structures-files/README.md) | Big-O time & space complexity |
| 5 | [Object-Oriented Python, Trees/Heaps & Classic Design Patterns](weeks/week-05-object-oriented-python-trees/README.md) | Binary Trees, Binary Search Trees intuition, and Min-Heaps / Priority Queues |
| 6 | [Modern Python — Typing, Tries & Behavioral Patterns](weeks/week-06-modern-python-typing-tries/README.md) | Trie |
| 7 | [Concurrency, Asyncio & Task Graphs](weeks/week-07-concurrency-asyncio-task-graphs/README.md) | Graphs & Topological Sort |
| 8 | [Packaging, Tooling & Phase 1 Capstone](weeks/week-08-packaging-tooling-phase-1/README.md) | Facade pattern |

### Phase 2: Databases, Big Data & Backend System Design

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 9 | [SQL Mastery, B-Trees & Relational Design](weeks/week-09-sql-mastery-b-trees/README.md) | B-Tree & B+Tree balanced search tree mechanics |
| 10 | [SQL & NoSQL Connections, Transactions & Persistence Patterns](weeks/week-10-sql-nosql-connections-transactions/README.md) | Repository, Unit of Work |
| 11 | [Data Engineering — Pandas & DuckDB vs. PySpark](weeks/week-11-data-engineering-pandas-duckdb/README.md) | External Merge Sort, Hash Partitioning, and MapReduce |
| 12 | [FastAPI Fundamentals & API Design Principles](weeks/week-12-fastapi-fundamentals-api-design/README.md) | Dependency Injection |
| 13 | [API Security, Auth & Defense-in-Depth](weeks/week-13-api-security-auth-defense/README.md) | Middleware / Interceptor pattern |
| 14 | [Caching, Queues, Rate Limiting & LRU Internals](weeks/week-14-caching-queues-rate-limiting/README.md) | LRU Cache from scratch |

### Phase 3: Testing, Cloud, Multi-Region & Production System Design

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 15 | [Unit & Integration Testing with pytest](weeks/week-15-unit-integration-testing-pytest/README.md) | Test Doubles |
| 16 | [End-to-End (E2E) Testing & API Workflows](weeks/week-16-end-end-e2e-testing/README.md) | Page Object Model |
| 17 | [Load, Stress & Performance Engineering](weeks/week-17-load-stress-performance-engineering/README.md) | Little's Law |
| 18 | [Docker, Compose & CI/CD Pipelines](weeks/week-18-docker-compose-ci-cd/README.md) | Build/CI pipeline DAG scheduling |
| 19 | [AWS Core Services (Hands-On with LocalStack First)](weeks/week-19-aws-core-services-hands/README.md) | Dead-Letter Queue |
| 20 | [Infrastructure as Code (Terraform) & Deployment Strategies](weeks/week-20-infrastructure-as-code-terraform/README.md) | Declarative Reconciliation, Idempotent Convergence, and zero-downtime... |
| 21 | [Multi-Instance & Multi-Region High Availability](weeks/week-21-multi-instance-multi-region/README.md) | Consistent Hashing ring algorithm |
| 22 | [Monitoring, Observability & Incident Response](weeks/week-22-monitoring-observability-incident-response/README.md) | Probabilistic streaming sketches |

### Phase 4: Applied AI & GenAI System Design

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 23 | [AI Fundamentals & Tokenization Internals](weeks/week-23-ai-fundamentals-tokenization/README.md) | Byte-Pair Encoding |
| 24 | [Integrating AI Models into Production APIs](weeks/week-24-integrating-ai-models-into/README.md) | Adapter |
| 25 | [Embeddings & Vector Search Internals](weeks/week-25-embeddings-vector-search/README.md) | Nearest Neighbor Search — brute-force O(n·d) vs. HNSW |
| 26 | [Retrieval-Augmented Generation (RAG) Architecture](weeks/week-26-retrieval-augmented-generation-rag/README.md) | Inverted Index |
| 27 | [AI Agents, Tool Calling & Stateful Graphs](weeks/week-27-ai-agents-tool-calling/README.md) | Finite State Machines |
| 28 | [LLM Evaluations, Guardrails & Security Architecture](weeks/week-28-llm-evaluations-guardrails-security/README.md) | Chain of Responsibility |

### Phase 5: Math, Classical ML & Deep Learning

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 29 | [Just-in-Time Math for ML (Visual & Code-First)](weeks/week-29-just-time-math-ml/README.md) | Memoization / Dynamic Programming preview |
| 30 | [Classical ML Fundamentals & Tree Algorithms](weeks/week-30-classical-ml-fundamentals-tree/README.md) | Greedy Algorithms |
| 31 | [Unsupervised Learning, Metrics & Error Analysis](weeks/week-31-unsupervised-learning-metrics-error/README.md) | Iterative convergence algorithms |
| 32 | [Serving ML Models & MLOps System Design](weeks/week-32-serving-ml-models-mlops/README.md) | Registry pattern, Shadow Deployment, Canary Rollouts, Feedback Loops, and preventing... |
| 33 | [Neural Networks & Autograd from Scratch (NumPy)](weeks/week-33-neural-networks-autograd-scratch/README.md) | Computational Graph + Reverse-Mode Topological Sort |
| 34 | [Deep Learning with PyTorch](weeks/week-34-deep-learning-pytorch/README.md) | Template Method |
| 35 | [CNNs, Sequence Models & Multimodal Intuition](weeks/week-35-cnns-sequence-models-multimodal/README.md) | 2D Sliding Window |

### Phase 6: Building, Fine-Tuning & Scaling Custom AI/ML Models

| Week | Topic | Featured DSA, pattern or design idea |
| --- | --- | --- |
| 36 | [Transformers & Self-Attention From Scratch](weeks/week-36-transformers-self-attention-scratch/README.md) | All-to-all pairwise graph |
| 37 | [Pretraining a Mini-GPT From Scratch](weeks/week-37-pretraining-mini-gpt-scratch/README.md) | Top-k / Nucleus |
| 38 | [Fine-Tuning LLMs — SFT, LoRA & QLoRA](weeks/week-38-fine-tuning-llms-sft/README.md) | Low-Rank Matrix Factorization |
| 39 | [Alignment & Preference Tuning (DPO, RLHF & Synthetic Data)](weeks/week-39-alignment-preference-tuning-dpo/README.md) | Pairwise Ranking |
| 40 | [Inference Optimization, Quantization & Serving Open Models](weeks/week-40-inference-optimization-quantization-serving/README.md) | KV Cache |
| 41 | [Advanced Custom ML — Cost-Optimal Hybrid AI Systems](weeks/week-41-advanced-custom-ml-cost/README.md) | Model Cascade / Router Pattern |
| 42 | [Final Capstone — ScholarStack v1.0 & Complete System Design Spec](weeks/week-42-final-capstone-scholarstack-v1/README.md) | Full HLD + LLD System Design Document with back-of-the-envelope capacity math |

## How every week is laid out

Every week folder follows the same formula, so the routine becomes muscle memory.

| File | What it is |
| --- | --- |
| `README.md` | Explanation, key mental models and a cheat sheet |
| `diagram.mmd` | Editable Mermaid diagram, also shown in the README |
| `lesson.py` or `lesson.ipynb` | Runnable, heavily commented walkthrough |
| `challenges/bronze.md` | Guided warm-up, about 30 minutes |
| `challenges/silver.md` | Independent build, 60 to 90 minutes, auto-graded with pytest |
| `challenges/gold.md` | Open-ended stretch, about 2 hours, portfolio-worthy |
| `tests/` | The pytest suite that grades Silver |
| `solution/` | Your own code for the week's challenges |

## A study week

| Session | Time | What to do |
| --- | --- | --- |
| 1 | 1 to 1.5 hours | Read the README, redraw the diagram, run `lesson.py` line by line |
| 2 | 30 to 45 minutes | Bronze challenge |
| 3 and 4 | 2 to 3 hours | Silver challenge until `pytest` is green |
| 5 | about 2 hours | Gold challenge, or ScholarStack work in capstone weeks |
| 6 | 30 minutes | Journal entry, tick PROGRESS.md, commit and push |

Four habits that make it stick:

1. **Predict, run, explain.** Before running code, write down what it will print.
2. **Teach it back.** Explain the week's diagram out loud in two minutes with no notes.
3. **Spaced review.** Revisit each week's cheat sheet 1 day, 1 week and 1 month later.
4. **Use AI as a tutor, not a ghostwriter.** Ask it to explain an error or give a hint, and write every line yourself.

## New to Python?

Weeks 1 and 2 are about tools, and Week 3 starts Python at speed. If you have never written code, work through the [Python basics primer](primer/python-basics.md) alongside Weeks 1 to 3.

## Where this plan comes from

The syllabus is in [SYLLABUS.md](SYLLABUS.md). It was written as a head start for an incoming Penn State Artificial Intelligence Engineering student; first-year courses there begin with programming fundamentals and data structures ([Penn State bulletin](https://bulletins.psu.edu/undergraduate/colleges/engineering/artificial-intelligence-engineering-bs)).
