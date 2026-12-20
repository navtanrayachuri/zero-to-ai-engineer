# Zero to AI Engineer: complete 42-week syllabus

**Audience:** curious 12th graders and self-taught beginners. **Prerequisites:** basic high-school algebra and a laptop. **Pacing:** 42 weeks at about 8 to 10 hours a week. **Default stack:** zero cost (local Docker, SQLite and DuckDB, LocalStack for AWS simulation, Google Colab and Kaggle free GPUs).

**Cross-cutting threads:** data structures and algorithms (DSA), software design patterns and system design principles are woven into the weeks where engineers use them. **Flagship project:** ScholarStack, an AI study assistant that starts as a Python CLI in Week 1 and finishes as a tested, multi-region, monitored, fine-tuned LLM application by Week 42.

## Phase 1: Foundations, DSA & Modern Python (Weeks 1 to 8)

**Phase capstone:** CLI ScholarStack v0.1: a flashcard and study-log manager, packaged and installable via uv/pip.

### Week 1: [Developer Environment, Linux CLI & How the Web Works](weeks/week-01-developer-environment-linux-cli/README.md)

- **Topics:** Terminal navigation (ls, cd, grep, pipes, permissions), VS Code setup, uv/virtual environments, Python installation, HTTP/DNS/request-response intuition.
- **System Design:** Client-server model, latency vs. throughput intuition, environment isolation.
- **Diagram:** Request-response lifecycle (Terminal/Browser → DNS → Server → File System) + local virtual environment isolation diagram.
- **Bronze:** Create a project folder tree from the terminal and run a Python script inside an isolated virtual environment that prints system info.
- **Silver:** Write a Bash + Python setup checker script that verifies Python version, virtual env activation, and folder structure with exit codes.
- **Gold:** Build an automated doctor.py CLI tool that audits a learner's laptop setup and outputs a color-coded readiness report.

### Week 2: [Git, GitHub & Collaborative Workflows](weeks/week-02-git-github-collaborative-workflows/README.md)

- **Topics:** init, add, commit, status, diff, branching, merging, resolving merge conflicts, Pull Requests, .gitignore, Conventional Commits.
- **DSA:** Directed Acyclic Graph (DAG) intuition — every commit points to its parent commit(s).
- **Diagram:** Git commit DAG + three-tree architecture (Working Directory → Staging Area → Local Repo → Remote GitHub).
- **Bronze:** Initialize a repo, make 3 structured commits, create a branch, and open/merge a PR to yourself.
- **Silver:** Intentionally trigger and cleanly resolve a merge conflict across two feature branches modifying the same README table.
- **Gold:** Fork a practice repo, add a .github/PULL_REQUEST_TEMPLATE.md, write a clear PR description, and squash-merge a multi-commit feature.

### Week 3: [Python Core Fundamentals & Recursion](weeks/week-03-python-core-fundamentals-recursion/README.md)

- **Topics:** Variables, types (int, float, str, bool, None), conditionals, loops (for, while), f-strings, functions, scope, docstrings, debugging with breakpoints.
- **DSA:** Call stack mechanics, recursion vs. iteration, base cases, and stack overflow intuition.
- **Diagram:** Python call stack frame diagram showing local vs. global scope and recursive unwinding.
- **Bronze:** Implement unit converters and a quiz grader function passing 10 pre-written assertions.
- **Silver:** Build a command-line Pomodoro & study session timer that validates user input and calculates daily study streaks.
- **Gold:** Build a text-based flashcard trainer that uses a simple recursive folder/topic walker to load nested study decks.

### Week 4: [Core Data Structures, Files & Big-O Intuition](weeks/week-04-core-data-structures-files/README.md)

- **Topics:** Dynamic arrays (list), tuples, hash tables (dict/set), stacks (list), queues (collections.deque), JSON/CSV I/O (pathlib), exception handling.
- **DSA:** Big-O time & space complexity (O(1), O(n), O(n log n), O(n²)), hash collision intuition, two pointers, and sliding window patterns.
- **System Design:** Separation of Concerns (I/O vs. core logic).
- **Diagram:** Hash table lookup (O(1)) vs. linear scan (O(n)) + sliding window moving over a study-log time series.
- **Bronze:** Parse a CSV of study logs using pathlib and summarize total minutes per subject into a JSON report.
- **Silver:** Refactor an O(n²) duplicate-finder script into O(n) using sets/dicts, and implement a sliding-window calculator for the best 7-day study streak.
- **Gold:** Add persistent JSON storage and graceful corruption recovery (atomic write-to-temp-then-rename pattern) to your ScholarStack flashcard CLI.

### Week 5: [Object-Oriented Python, Trees/Heaps & Classic Design Patterns](weeks/week-05-object-oriented-python-trees/README.md)

- **Topics:** Classes, __init__, @dataclass, dunder methods (__repr__, __eq__, __lt__), inheritance vs. composition, abstract base classes (abc), SOLID principles.
- **DSA:** Binary Trees, Binary Search Trees intuition, and Min-Heaps / Priority Queues (heapq) for always fetching the next-due flashcard in O(log n).
- **Design Patterns:** Strategy (swappable schedulers), Factory (creating cards by type), and Repository (abstracting storage).
- **Diagram:** UML class diagram comparing inheritance vs. composition + Min-Heap tree array representation for card due times.
- **Bronze:** Convert raw flashcard dictionaries into validated @dataclass objects and rank due cards with heapq.
- **Silver:** Implement a pluggable Scheduler interface (Strategy pattern: RandomScheduler vs. MinHeapDueScheduler) and a CardFactory.
- **Gold:** Build ScholarStack v0.1 supporting multiple decks, tags, Markdown export, and clean Repository abstraction so storage can swap from JSON to SQL later.

### Week 6: [Modern Python — Typing, Tries & Behavioral Patterns](weeks/week-06-modern-python-typing-tries/README.md)

- **Topics:** Static typing (mypy/pyright), Optional, Union, TypedDict, Protocol, closures, decorators, iterators & generators (yield), memory efficiency.
- **DSA:** Trie (Prefix Tree) for instant autocomplete search across card tags and deck titles.
- **Design Patterns:** Decorator (@timer, @retry), Iterator (lazy generators), and Chain of Responsibility (composable text-processing pipeline).
- **Diagram:** Decorator wrapper flow + Trie prefix search tree (p → y → t → h → o → n).
- **Bronze:** Add full type annotations to a legacy untyped module until mypy --strict passes with zero errors.
- **Silver:** Write a @retry(max_attempts, backoff) decorator and a generator streaming a 100 MB simulated log file without loading it into RAM.
- **Gold:** Implement a typed Trie index for instant flashcard tag autocomplete plus a lazy generator pipeline (tokenize → clean → deduplicate → batch).

### Week 7: [Concurrency, Asyncio & Task Graphs](weeks/week-07-concurrency-asyncio-task-graphs/README.md)

- **Topics:** Processes vs. threads vs. coroutines, GIL intuition, asyncio (async/await, gather, TaskGroup), httpx, semaphores, concurrent.futures.
- **DSA:** Graphs & Topological Sort (Kahn's algorithm) for ordering dependent async tasks without cycles.
- **Design Patterns & System Design:** Producer-Consumer queue pattern, Bulkhead (semaphore concurrency cap), I/O-bound vs. CPU-bound scaling.
- **Diagram:** Event loop timeline comparing sequential I/O (3 × 1s = 3s) vs. asyncio.gather (~1s) + task dependency DAG.
- **Bronze:** Rewrite 5 sequential sleep-based simulated API calls into concurrent asyncio.gather calls and verify speedup.
- **Silver:** Build an async web metadata fetcher with httpx, a Semaphore(5) bulkhead limit, retries, and per-URL timeout handling.
- **Gold:** Write a topological task runner that executes independent stages in parallel via asyncio and raises a clear error on circular dependencies.

### Week 8: [Packaging, Tooling & Phase 1 Capstone](weeks/week-08-packaging-tooling-phase-1/README.md)

- **Topics:** pyproject.toml, ruff (linting/formatting), typer CLIs, structured logging, publishing to TestPyPI, reading tracebacks systematically.
- **Design Patterns:** Facade pattern (exposing one clean CLI/SDK API over multiple internal modules).
- **Diagram:** End-to-end Python project lifecycle (Source → ruff + mypy → pytest → Wheel build → Installable CLI).
- **Bronze:** Replace all print() calls in a module with structured logging and configure a pyproject.toml with ruff.
- **Silver:** Wrap ScholarStack internals behind a clean Facade and package it as a src/-layout CLI installable via uv tool install ..
- **Gold:** Add rich terminal tables, shell completion, and publish ScholarStack v0.1 to TestPyPI with a clean release tag (v0.1.0).

## Phase 2: Databases, Big Data & Backend System Design (Weeks 9 to 14)

**Phase capstone:** ScholarStack v0.2: a containerized FastAPI backend with PostgreSQL, Redis caching and a PySpark analytics pipeline.

### Week 9: [SQL Mastery, B-Trees & Relational Design](weeks/week-09-sql-mastery-b-trees/README.md)

- **Topics:** Tables, PK/FK constraints, normalization (1NF–3NF), JOINs, GROUP BY, HAVING, CTEs, window functions (RANK, LAG), EXPLAIN QUERY PLAN.
- **DSA:** B-Tree & B+Tree balanced search tree mechanics (why database indexes turn O(n) scans into O(log n) disk lookups).
- **System Design:** Normalization vs. denormalization, read-heavy vs. write-heavy schema trade-offs.
- **Diagram:** Entity-Relationship Diagram (ERD) for users, decks, flashcards, and review_events + B+Tree leaf-node linked scan diagram.
- **Bronze:** Design the 4-table SQLite schema and write 8 core CRUD/aggregation queries.
- **Silver:** Solve 5 analytical SQL challenges (7-day rolling streak, hardest decks by fail rate, retention cohort) using CTEs and window functions.
- **Gold:** Benchmark a query on 500,000 review events before and after adding composite indexes, documenting EXPLAIN ANALYZE results.

### Week 10: [SQL & NoSQL Connections, Transactions & Persistence Patterns](weeks/week-10-sql-nosql-connections-transactions/README.md)

- **Topics:** PostgreSQL (psycopg/SQLAlchemy 2.0), migrations (Alembic), MongoDB (pymongo), parameterized queries (SQL injection defense).
- **Design Patterns:** Repository, Unit of Work (atomic multi-table transactions), and Adapter (unified SQL/NoSQL interface).
- **System Design:** ACID transactions vs. BASE eventual consistency, connection pooling, Polyglot Persistence (right DB for the data shape).
- **Diagram:** Relational row/join model vs. document store nested JSON model + connection pool lifecycle.
- **Bronze:** Spin up Postgres and MongoDB via docker-compose.yml and run basic CRUD scripts against both.
- **Silver:** Build a SQLAlchemy Repository + Unit of Work layer with Alembic migrations, proving parameterized queries block ' OR 1=1 --.
- **Gold:** Build a dual-store adapter saving structured flashcards in Postgres and flexible study-note snapshots in MongoDB, plus a 1-page trade-off spec.

### Week 11: [Data Engineering — Pandas & DuckDB vs. PySpark](weeks/week-11-data-engineering-pandas-duckdb/README.md)

- **Topics:** DataFrames, vectorization, cleaning missing values, joins, aggregations, Parquet vs. CSV, DuckDB for local analytics, PySpark architecture (Driver, Executors, Partitions, Lazy Evaluation, Shuffles).
- **DSA:** External Merge Sort, Hash Partitioning, and MapReduce (map/shuffle/reduce) algorithms for data bigger than RAM.
- **System Design:** Batch vs. Stream processing, data skew & hot partitions, when to choose Pandas vs. DuckDB vs. PySpark.
- **Diagram:** Single-node RAM execution (Pandas) vs. distributed Spark cluster execution (Driver → Workers → Partition Shuffle).
- **Bronze:** Load a Parquet dataset of study events in both Pandas and PySpark and compute identical summary stats.
- **Silver:** Vectorize a slow Pandas loop, then rewrite an ETL job in PySpark avoiding .collect() and minimizing expensive shuffles.
- **Gold:** Benchmark 10k, 1M, and 10M synthetic rows comparing runtime and peak RAM across Pandas, DuckDB, and PySpark with a clear decision matrix.

### Week 12: [FastAPI Fundamentals & API Design Principles](weeks/week-12-fastapi-fundamentals-api-design/README.md)

- **Topics:** RESTful resource design, HTTP verbs/status codes, FastAPI routing, Pydantic v2 validation, OpenAPI/Swagger docs.
- **Design Patterns:** Dependency Injection (IoC) via Depends() and Data Transfer Object (DTO) via Pydantic schemas.
- **System Design:** Stateless API design, API versioning (/v1/), offset vs. cursor pagination trade-offs, backward compatibility.
- **Diagram:** FastAPI request lifecycle (Client → ASGI/Uvicorn → Pydantic DTO → DI Container → Route → DB → JSON Response).
- **Bronze:** Build CRUD endpoints for /v1/decks and /v1/cards with strict Pydantic v2 validation and clean 404/422 errors.
- **Silver:** Add cursor-based pagination (explain why OFFSET 100000 slows down), search/filter query params, and standardized error envelopes.
- **Gold:** Expose ScholarStack v0.2 REST endpoints importing/exporting Markdown decks with full OpenAPI examples and interactive docs.

### Week 13: [API Security, Auth & Defense-in-Depth](weeks/week-13-api-security-auth-defense/README.md)

- **Topics:** Password hashing (argon2/bcrypt), JWT access/refresh tokens, OAuth2 Bearer flow, RBAC, CORS, secrets management (.env).
- **Design Patterns:** Middleware / Interceptor pattern (auth, request logging, security headers).
- **System Design:** Defense-in-Depth, Least Privilege, Idempotency Keys (safe retries without duplicate records).
- **Diagram:** JWT authentication sequence diagram (Login → Verify hash → Sign token → Bearer header → Middleware check → Protected route).
- **Bronze:** Add user registration/login with hashed passwords and protect /decks behind a get_current_user dependency.
- **Silver:** Implement access + refresh token rotation and strict ownership checks so User A gets 403/404 when requesting User B's decks.
- **Gold:** Add idempotency-key support (Idempotency-Key header) for review-event writes so retrying a timed-out request never double-counts a review.

### Week 14: [Caching, Queues, Rate Limiting & LRU Internals](weeks/week-14-caching-queues-rate-limiting/README.md)

- **Topics:** Redis (GET/SET/TTL, cache invalidation), async background jobs (FastAPI BackgroundTasks vs. Celery/RQ), webhooks intuition.
- **DSA:** LRU Cache from scratch (Doubly Linked List + Hash Map for O(1) get/put) and Token Bucket / Sliding Window Log rate-limiting algorithms.
- **Design Patterns & System Design:** Observer / Pub-Sub, Cache-Aside vs. Write-Through, Backpressure, and decoupling slow work via queues.
- **Diagram:** Cache-aside read path (API → Redis hit/miss → Postgres → populate TTL) + LRU doubly-linked-list eviction diagram.
- **Bronze:** Cache /analytics/summary in Redis with a 60-second TTL and measure latency drop.
- **Silver:** Implement an O(1) LRU Cache from scratch (passing strict unit tests) and a Redis sliding-window rate limiter returning 429 + Retry-After.
- **Gold:** Offload bulk CSV flashcard imports to a background queue worker with a polling /jobs/{id} status endpoint and backpressure limits.

## Phase 3: Testing, Cloud, Multi-Region & Production System Design (Weeks 15 to 22)

**Phase capstone:** ScholarStack v0.3: CI/CD-tested, Dockerized, load-tested, deployed to multi-instance/multi-region AWS (or simulated locally with Terraform + LocalStack), with live dashboards and alerts.

### Week 15: [Unit & Integration Testing with pytest](weeks/week-15-unit-integration-testing-pytest/README.md)

- **Topics:** AAA pattern (Arrange-Act-Assert), fixtures, parametrize, coverage reports, ephemeral Postgres/Redis containers (testcontainers).
- **Design Patterns:** Test Doubles (Dummy, Stub, Fake, Mock, Spy) and Builder pattern for readable test data factories.
- **Diagram:** The Testing Pyramid (fast unit tests → integration tests → targeted E2E tests).
- **Bronze:** Write 15 parameterized unit tests covering flashcard scheduling edge cases with >85% coverage.
- **Silver:** Build a FastAPI integration test suite using httpx.AsyncClient and an ephemeral test database rolled back between tests.
- **Gold:** Write a fluent CardBuilder test factory and contract tests enforcing a minimum 85% coverage gate in pytest.

### Week 16: [End-to-End (E2E) Testing & API Workflows](weeks/week-16-end-end-e2e-testing/README.md)

- **Topics:** Black-box E2E journeys, Playwright/API flow testing, test data seeding & teardown, flaky-test elimination, post-deploy smoke tests.
- **Design Patterns:** Page Object Model (POM) / modular workflow helpers so UI/API changes only update one place.
- **Diagram:** Full E2E critical path sequence (Sign up → Create deck → Add card → Study review → Verify analytics → Delete account).
- **Bronze:** Write an automated E2E script covering the happy-path signup-to-review flow against a live Docker Compose stack.
- **Silver:** Build negative-path E2E tests (expired token, invalid CSV, duplicate email, rate limit triggered) running in CI.
- **Gold:** Refactor tests using a Page/Workflow Object layer and run them as a reusable smoke-test suite targeting staging or prod.

### Week 17: [Load, Stress & Performance Engineering](weeks/week-17-load-stress-performance-engineering/README.md)

- **Topics:** Latency percentiles (p50, p95, p99), throughput (RPS), k6 or Locust, profiling Python (py-spy/cProfile).
- **System Design:** Little's Law (L = λW — concurrency = throughput × latency), Amdahl's Law (parallel speedup ceiling), tail-latency amplification, and bottleneck identification (CPU vs. RAM vs. DB pool).
- **Diagram:** Latency percentile distribution curve showing why p99 matters more than averages + bottleneck diagnostic flowchart.
- **Bronze:** Write a Locust or k6 script simulating 50 concurrent users hitting read endpoints and capture p50/p95/p99.
- **Silver:** Deliberately induce an N+1 query bottleneck, verify it with cProfile/load charts, fix it, and document the before/after delta.
- **Gold:** Run a soak test and a 10× spike test, use Little's Law to estimate required DB pool size, and document the breaking-point RPS.

### Week 18: [Docker, Compose & CI/CD Pipelines](weeks/week-18-docker-compose-ci-cd/README.md)

- **Topics:** Images vs. containers, layers & caching, multi-stage Dockerfiles, non-root security, health checks, GitHub Actions (lint → test → build → scan → push).
- **DSA & System Design:** Build/CI pipeline DAG scheduling; Immutable Infrastructure and 12-Factor App principles (config in env, stateless processes, logs as streams).
- **Diagram:** Multi-stage Docker build (Builder stage → Slim runtime image) + GitHub Actions CI DAG.
- **Bronze:** Write a clean Dockerfile and .dockerignore for FastAPI, running as a non-root user with a /health check.
- **Silver:** Shrink image size by >50% using multi-stage builds and wire up GitHub Actions running ruff, mypy, and pytest on every PR.
- **Gold:** Add container vulnerability scanning (Trivy), immutable Git-SHA image tagging, and push to GitHub Container Registry (GHCR).

### Week 19: [AWS Core Services (Hands-On with LocalStack First)](weeks/week-19-aws-core-services-hands/README.md)

- **Topics:** IAM least privilege, VPC basics (subnets, security groups, NAT), S3 (presigned URLs), RDS (Postgres), SQS (queues + DLQ), Secrets Manager, CloudWatch.
- **Design Patterns & System Design:** Dead-Letter Queue (DLQ) & Sidecar patterns, Blast-Radius Isolation, and eliminating Single Points of Failure (SPOFs).
- **Diagram:** AWS VPC architecture showing public ALB subnet, private app subnet, and isolated DB subnet.
- **Bronze:** Connect FastAPI to S3 (via LocalStack) to upload/download deck attachments using presigned URLs.
- **Silver:** Move DB credentials to Secrets Manager and route async imports through SQS with a DLQ retry policy.
- **Gold:** Author a least-privilege IAM policy JSON audited to contain zero wildcard (*) actions/resources, plus a monthly AWS cost-estimate breakdown.

### Week 20: [Infrastructure as Code (Terraform) & Deployment Strategies](weeks/week-20-infrastructure-as-code-terraform/README.md)

- **Topics:** Declarative IaC, Terraform providers/resources/variables/state, remote state locking, ECS/Fargate (or EC2 Auto Scaling), rolling vs. blue/green vs. canary deployments.
- **System Design:** Declarative Reconciliation, Idempotent Convergence, and zero-downtime Expand-and-Contract database migrations.
- **Diagram:** Blue/Green traffic switch at the load balancer + Terraform plan → apply state convergence loop.
- **Bronze:** Author a Terraform module provisioning an S3 bucket and SQS queue against LocalStack (plan + apply + destroy).
- **Silver:** Deploy ScholarStack v0.3 behind a load balancer with rolling updates and automated rollback on health-check failure.
- **Gold:** Design a reusable Terraform staging/prod layout and write out a zero-downtime expand-and-contract migration for renaming a live column.

### Week 21: [Multi-Instance & Multi-Region High Availability](weeks/week-21-multi-instance-multi-region/README.md)

- **Topics:** Horizontal scaling, load balancing, health checks & auto-scaling, Route 53 failover, DB read replicas, RPO/RTO targets.
- **DSA & Distributed Systems:** Consistent Hashing ring algorithm (why naive hash(key) % N breaks when servers scale) + Quorums intuition.
- **Design Patterns & System Design:** CAP / PACELC Theorem, Circuit Breaker & Retry with Exponential Backoff + Jitter, Active-Passive vs. Active-Active, Sharding & Replication.
- **Diagram:** Multi-region architecture (Route 53 → Region A Primary ↔ Region B Failover) + Consistent Hashing ring.
- **Bronze:** Run 3 stateless FastAPI instances behind Nginx/Traefik locally and verify round-robin routing.
- **Silver:** Implement a ConsistentHashRing class in Python (comparing key movement vs. modulo hashing when adding a node), and kill 1 API container mid-load-test to prove zero dropped requests.
- **Gold:** Author a multi-region active-passive Terraform blueprint plus a disaster-recovery runbook stating concrete RPO/RTO targets and CAP trade-offs.

### Week 22: [Monitoring, Observability & Incident Response](weeks/week-22-monitoring-observability-incident-response/README.md)

- **Topics:** Logs/Metrics/Traces, structured JSON logs + correlation IDs, Prometheus & Grafana, OpenTelemetry tracing, Alertmanager, blameless postmortems.
- **DSA:** Probabilistic streaming sketches (HyperLogLog / Reservoir Sampling intuition for counting millions of unique users/latencies in bounded RAM).
- **System Design:** The 4 Golden Signals (Latency, Traffic, Errors, Saturation), SLIs / SLOs / Error Budgets, and Graceful Degradation.
- **Diagram:** Observability pipeline (FastAPI + OTel → Prometheus/Loki/Tempo → Grafana → Alertmanager).
- **Bronze:** Emit structured JSON logs with a unique request_id on every API call and expose a /metrics endpoint.
- **Silver:** Add Prometheus + Grafana to Docker Compose with a dashboard plotting the 4 Golden Signals and DB pool usage.
- **Gold:** Wire up distributed tracing across API → Redis → DB, trigger a synthetic SLO burn-rate alert, and write a blameless postmortem.

## Phase 4: Applied AI & GenAI System Design (Weeks 23 to 28)

**Phase capstone:** ScholarStack v0.4: a production RAG and tool-calling AI tutor with automated evaluation, guardrails, token/cost tracking and streaming endpoints.

### Week 23: [AI Fundamentals & Tokenization Internals](weeks/week-23-ai-fundamentals-tokenization/README.md)

- **Topics:** Rule-based vs. ML vs. GenAI, tokens & context windows, next-token prediction, temperature/top-p/top-k, embeddings intuition, API models vs. open-weight local models (Ollama).
- **DSA:** Byte-Pair Encoding (BPE) greedy merge algorithm (hash-counted adjacent pairs merged iteratively).
- **Diagram:** Text → BPE Tokenizer → Token IDs → Forward Pass → Probability Distribution → Sampling → Next Token loop.
- **Bronze:** Inspect token counts and cost differences across 3 prompt styles using a tokenizer library (tiktoken).
- **Silver:** Implement a tiny educational BPE tokenizer trainer in pure Python on a paragraph of text and visualize the merge rules.
- **Gold:** Build a cost-and-latency estimator comparing token budgets for 1k, 100k, and 1M monthly queries across commercial and local models.

### Week 24: [Integrating AI Models into Production APIs](weeks/week-24-integrating-ai-models-into/README.md)

- **Topics:** Prompt engineering (few-shot, system prompts, delimiters), strict structured outputs (JSON Schema / Pydantic), SSE token streaming, fallback routing.
- **Design Patterns:** Adapter (unified multi-provider LLM client), Gateway (centralized auth/cost/logging), Circuit Breaker (provider outage failover), and Semantic Cache.
- **Diagram:** Resilient LLM gateway (Client → FastAPI → Semantic Cache → Primary Model → Fallback Model → Pydantic Validator → SSE Stream).
- **Bronze:** Add a /generate-flashcards endpoint converting pasted lecture notes into validated Pydantic Flashcard JSON objects.
- **Silver:** Stream tutor explanations token-by-token via SSE with automatic circuit-breaker fallback to a backup provider on timeout/429.
- **Gold:** Build a unified LLM provider Adapter supporting OpenAI-compatible APIs + local Ollama with per-user token accounting in Postgres.

### Week 25: [Embeddings & Vector Search Internals](weeks/week-25-embeddings-vector-search/README.md)

- **Topics:** Dense vector intuition, cosine similarity vs. dot product vs. Euclidean distance, chunking strategies, pgvector vs. Qdrant/Chroma, metadata filtering.
- **DSA:** Nearest Neighbor Search — brute-force O(n·d) vs. HNSW (Hierarchical Navigable Small World) layered proximity graphs and IVF (clustering buckets).
- **System Design:** Index-time vs. query-time latency/recall trade-offs, pre-filtering vs. post-filtering.
- **Diagram:** Document → Chunker → Embedding Model → HNSW layered graph index ← Query Embedding ← Top-k Similarity Search.
- **Bronze:** Embed 50 study notes, compute cosine similarities in NumPy, and print top-3 matches for 5 test questions.
- **Silver:** Enable pgvector in Postgres, store chunk embeddings with metadata (deck_id, subject), and expose filtered similarity search.
- **Gold:** Compare 3 chunking strategies (200 tokens, 500 tokens, semantic sections) and measure recall@k vs. latency on a 30-question test set.

### Week 26: [Retrieval-Augmented Generation (RAG) Architecture](weeks/week-26-retrieval-augmented-generation-rag/README.md)

- **Topics:** Hybrid search (BM25 + dense vectors), cross-encoder reranking, citation grounding, abstention ("I don't know"), incremental re-indexing.
- **DSA:** Inverted Index (how BM25 keyword search works in O(1) term lookup) + Reciprocal Rank Fusion (RRF) merging ranked lists.
- **System Design:** CQRS-style split between Offline Indexing Pipeline (write-heavy/async) and Online Retrieval + Generation Pipeline (read-heavy/low-latency).
- **Diagram:** Offline Indexing Pipeline (Docs → Hash Check → Chunk → Embed → DB) vs. Online Serving Pipeline (Query → Hybrid Search → RRF → Rerank → LLM + Citations).
- **Bronze:** Connect pgvector search to an LLM to answer student questions strictly using retrieved notes with inline citations.
- **Silver:** Implement a tiny Inverted Index + RRF merger in Python combining keyword scores with dense vector rankings.
- **Gold:** Add content-hash incremental re-indexing (skip unchanged docs) and confidence-threshold refusal logic.

### Week 27: [AI Agents, Tool Calling & Stateful Graphs](weeks/week-27-ai-agents-tool-calling/README.md)

- **Topics:** Function/tool calling schemas, ReAct loop, stateful workflows vs. open-ended agents, short-term vs. long-term memory, MCP intuition, loop/cost caps.
- **DSA:** Finite State Machines (FSM) and Cyclic Graph Traversal with visited/step limits (preventing infinite agent loops).
- **Design Patterns & System Design:** Command Pattern (encapsulating tool calls for audit/approval/undo), Sandboxing, and Bounded Autonomy.
- **Diagram:** Stateful agent graph (Plan → Execute Tool Command → Observe → Check Approval Gate → Respond / Stop at Max Steps).
- **Bronze:** Give your LLM tutor 2 deterministic tools (search_decks, get_study_streak) and execute tool calls safely in Python.
- **Silver:** Build a multi-step quiz-coach state machine capped at 5 steps that diagnoses weak topics, pulls notes, and generates a quiz.
- **Gold:** Wrap mutating tools (delete_deck, reset_progress) in the Command pattern with human-in-the-loop approval and full inspectable step traces.

### Week 28: [LLM Evaluations, Guardrails & Security Architecture](weeks/week-28-llm-evaluations-guardrails-security/README.md)

- **Topics:** Golden eval datasets, deterministic metrics vs. LLM-as-a-judge, RAG metrics (faithfulness, context recall), prompt-injection & jailbreak defenses, PII redaction, Langfuse/OTel tracing.
- **Design Patterns & System Design:** Chain of Responsibility (layered input/output guardrail pipeline), Fail-Open vs. Fail-Closed security policies, automated CI regression gates.
- **Diagram:** Guardrail pipeline + Automated LLM Eval Pipeline (Golden Dataset → Candidate RAG → Judge → Pass/Fail CI Gate).
- **Bronze:** Create a 25-question golden Q&A dataset computing citation presence and latency pass/fail rates.
- **Silver:** Implement an LLM-as-a-judge scorer checking faithfulness/groundedness and fail CI if score regresses by >5%.
- **Gold:** Build a pluggable guardrail chain (PII scrubber → prompt-injection detector → policy validator) with documented fail-closed rules and trace dashboards.

## Phase 5: Math, Classical ML & Deep Learning (Weeks 29 to 35)

**Phase capstone:** ScholarStack v0.5: a trained, tracked, served and drift-monitored model predicting flashcard recall probability (forgetting curve), plus a PyTorch neural model.

### Week 29: [Just-in-Time Math for ML (Visual & Code-First)](weeks/week-29-just-time-math-ml/README.md)

- **Topics:** Vectors, matrices, dot products, matrix multiplication, derivatives/partial derivatives, chain rule, probability/distributions, Bayes' theorem, cross-entropy intuition.
- **DSA:** Memoization / Dynamic Programming preview (why caching intermediate values makes gradients fast) + matrix multiplication complexity (O(n³) intuition).
- **Diagram:** Gradient descent rolling down a 2D loss landscape showing learning rate too small vs. optimal vs. overshooting.
- **Bronze:** Implement dot product, cosine similarity, and matrix multiplication in pure Python, then verify against NumPy.
- **Silver:** Implement 1D and 2D gradient descent in NumPy to minimize a quadratic loss function and plot convergence curves.
- **Gold:** Build an animation showing how learning rate and feature scaling affect gradient descent paths on an elongated valley.

### Week 30: [Classical ML Fundamentals & Tree Algorithms](weeks/week-30-classical-ml-fundamentals-tree/README.md)

- **Topics:** Train/val/test splits, data leakage prevention, linear/logistic regression, decision trees, random forests, gradient boosting (XGBoost/LightGBM), bias-variance trade-off, L1/L2 regularization.
- **DSA:** Greedy Algorithms (how decision trees pick the best split locally at each node) and Quickselect / Sorting (k-NN search intuition).
- **Diagram:** Leakage-free ML pipeline (Raw Data → Split FIRST → Fit Transform on Train Only → Train → Tune on Val → Test).
- **Bronze:** Train a logistic regression model predicting flashcard recall using a clean sklearn.pipeline.Pipeline.
- **Silver:** Compare Logistic Regression, Random Forest, and LightGBM with 5-fold cross-validation and proper preprocessing.
- **Gold:** Engineer domain features (time since review, difficulty, streak) and diagnose overfitting via learning curves.

### Week 31: [Unsupervised Learning, Metrics & Error Analysis](weeks/week-31-unsupervised-learning-metrics-error/README.md)

- **Topics:** K-Means, hierarchical clustering, PCA dimensionality reduction, precision/recall/F1, ROC-AUC vs. PR-AUC (imbalanced data), calibration, SHAP explanations.
- **DSA:** Iterative convergence algorithms (Lloyd's K-Means loop) and Top-k selection with heaps.
- **Diagram:** Confusion matrix anatomy mapping TP/FP/FN/TN to Precision, Recall, and F1 + business trade-off arrows.
- **Bronze:** Cluster similar flashcards using K-Means on TF-IDF/embedding vectors and plot 2D PCA projections.
- **Silver:** Evaluate an imbalanced recall dataset with PR-AUC, threshold tuning, and a confusion-matrix error breakdown.
- **Gold:** Generate SHAP explanations for individual predictions and write a Model Card documenting intended use, metrics, and failure modes.

### Week 32: [Serving ML Models & MLOps System Design](weeks/week-32-serving-ml-models-mlops/README.md)

- **Topics:** Experiment tracking (MLflow), model registry/versioning, batch vs. online real-time inference, ONNX intuition, data drift & concept drift monitoring.
- **Design Patterns & System Design:** Registry pattern, Shadow Deployment, Canary Rollouts, Feedback Loops, and preventing Training-Serving Skew.
- **Diagram:** End-to-end MLOps loop (Data → Training → MLflow Registry → FastAPI Serving → Logs → Drift Alert → Retrain).
- **Bronze:** Log parameters, metrics, and trained model artifacts to a local MLflow tracking server.
- **Silver:** Serve your recall-prediction model behind FastAPI /predict-recall sharing the exact same feature transform code used in training (no skew).
- **Gold:** Simulate feature drift (shifting review intervals) and build a PSI/KS-test script that flags drift and drafts a shadow-deployment test plan.

### Week 33: [Neural Networks & Autograd from Scratch (NumPy)](weeks/week-33-neural-networks-autograd-scratch/README.md)

- **Topics:** Perceptrons, activations (ReLU, Sigmoid, GELU, Softmax), forward pass, MSE/Cross-Entropy loss, vanishing/exploding gradients, SGD vs. Adam.
- **DSA:** Computational Graph + Reverse-Mode Topological Sort (the exact algorithm powering backpropagation / autodiff).
- **Diagram:** Computational graph of a tiny 2-layer MLP showing forward values on top arrows and backward gradients on bottom arrows.
- **Bronze:** Implement relu, sigmoid, softmax, and numerically stable cross-entropy (log-sum-exp).
- **Silver:** Build a tiny scalar autograd engine (with explicit topological sort .backward()) verified by numerical gradient checking.
- **Gold:** Train a 2-layer MLP from scratch in NumPy on a non-linear 2D dataset (spiral/moons) and plot its evolving decision boundary.

### Week 34: [Deep Learning with PyTorch](weeks/week-34-deep-learning-pytorch/README.md)

- **Topics:** Tensors, GPU/device management, autograd, nn.Module, Dataset & DataLoader, training/val loops, LR schedulers, dropout, LayerNorm/BatchNorm, mixed precision, checkpointing.
- **Design Patterns & System Design:** Template Method (nn.Module.forward), Observer/Hook (register_forward_hook), and Memory Hierarchy awareness (Disk → CPU RAM → GPU HBM).
- **Diagram:** Standard PyTorch training loop (zero_grad → Forward → Loss → backward → Clip Grads → optimizer.step) + CPU-to-GPU pipeline.
- **Bronze:** Re-implement Week 33's MLP using nn.Module and DataLoader, confirming matching accuracy.
- **Silver:** Train a small image classifier (Fashion-MNIST) with checkpointing, early stopping, and learning-curve logging.
- **Gold:** Attach a forward hook to inspect activation norms, add torch.amp mixed precision + gradient clipping, and benchmark pinned-memory throughput.

### Week 35: [CNNs, Sequence Models & Multimodal Intuition](weeks/week-35-cnns-sequence-models-multimodal/README.md)

- **Topics:** Convolutions, pooling, ResNet skip connections, RNN/LSTM bottlenecks, encoder-decoder intuition, contrastive learning (CLIP).
- **DSA:** 2D Sliding Window (convolution kernels) and Dynamic Programming / Recurrence (hidden-state propagation across time).
- **Diagram:** Side-by-side comparison of sequential RNN token processing vs. parallel Transformer matrix attention.
- **Bronze:** Build a minimal CNN block in PyTorch and verify output tensor shapes at every layer.
- **Silver:** Train a tiny character-level RNN/GRU to generate study-topic names and document its long-range memory breakdown.
- **Gold:** Build a multimodal search prototype indexing diagram images + text captions into a shared CLIP embedding space.

## Phase 6: Building, Fine-Tuning & Scaling Custom AI/ML Models (Weeks 36 to 42)

**Phase capstone:** ScholarStack v1.0: your own trained and fine-tuned mini-LLM behind a fast quantized inference server, benchmarked against commercial APIs, and documented as a full system design portfolio piece.

### Week 36: [Transformers & Self-Attention From Scratch](weeks/week-36-transformers-self-attention-scratch/README.md)

- **Topics:** Token + positional embeddings (sinusoidal & RoPE), Q/K/V, scaled dot-product attention, causal masking, multi-head attention, Pre-LN residual blocks, SwiGLU FFN.
- **DSA & System Design:** All-to-all pairwise graph (O(n²) attention time & memory scaling vs. context length n) and why long contexts are expensive.
- **Diagram:** Decoder-only Transformer block anatomy (LayerNorm → Masked Multi-Head Attention → + Residual → LayerNorm → FFN → + Residual).
- **Bronze:** Implement single-head causal self-attention in PyTorch and visualize the lower-triangular mask heatmap.
- **Silver:** Extend it into a batched MultiHeadAttention module and full TransformerBlock, verifying parameter counts and tensor shapes.
- **Gold:** Plot attention weight heatmaps across heads for an example sentence and measure memory growth from context length 128 to 2048.

### Week 37: [Pretraining a Mini-GPT From Scratch](weeks/week-37-pretraining-mini-gpt-scratch/README.md)

- **Topics:** Clean corpus prep, next-token shifting, causal LM loss, gradient accumulation, cosine LR decay with warmup, validation perplexity.
- **DSA & System Design:** Top-k / Nucleus (Top-p) Sampling (sorting/filtering probability distributions) + Sharded Streaming Data Loaders for datasets larger than RAM.
- **Diagram:** Autoregressive data shift (Input: [t0..t3] → Target: [t1..t4]) + cosine LR warmup schedule.
- **Bronze:** Write a dataset loader slicing tokenized text into overlapping (x, y) context windows with zero off-by-one bugs.
- **Silver:** Train a tiny decoder-only GPT (~10M–30M params on Colab/Kaggle free GPU) on a curated domain dataset and log train/val loss.
- **Gold:** Implement greedy, temperature, top-k, and top-p decoding from scratch, showing sample quality evolution at 10%, 50%, and 100% of training.

### Week 38: [Fine-Tuning LLMs — SFT, LoRA & QLoRA](weeks/week-38-fine-tuning-llms-sft/README.md)

- **Topics:** Base vs. Instruct models, chat templates, Supervised Fine-Tuning (SFT), assistant-only loss masking, catastrophic forgetting, LoRA & QLoRA 4-bit.
- **DSA & Design Patterns:** Low-Rank Matrix Factorization (W' = W + α/r · BA reducing trainable params by >95%) + Plugin / Adapter Pattern (hot-swapping tiny per-tenant LoRA adapters on one shared base model).
- **Diagram:** Frozen base matrix W in parallel with trainable low-rank adapters A and B.
- **Bronze:** Format 500 domain Q&A pairs into a strict chat JSONL dataset and verify assistant-only label masking.
- **Silver:** Fine-tune a small open-weight model (1B–3B) using LoRA/QLoRA on a free Colab/Kaggle GPU and compare before/after eval scores.
- **Gold:** Run an ablation comparing LoRA ranks (r=8, r=16, r=32) on task accuracy, trainable param count, and general-benchmark forgetting.

### Week 39: [Alignment & Preference Tuning (DPO, RLHF & Synthetic Data)](weeks/week-39-alignment-preference-tuning-dpo/README.md)

- **Topics:** Why SFT alone isn't enough, preference datasets (chosen vs. rejected), RLHF high-level loop (Reward Model + PPO), DPO intuition, GRPO/verifiable rewards intuition.
- **DSA & System Design:** Pairwise Ranking (Bradley-Terry / Elo intuition) and designing a Data Flywheel with deduplication/filtering to prevent model collapse.
- **Diagram:** 3-stage RLHF (SFT → Reward Model → PPO) vs. streamlined DPO (SFT → Direct Preference Optimization).
- **Bronze:** Create a 100-pair preference dataset contrasting grounded concise answers with hallucinated verbose ones.
- **Silver:** Run a short DPO training pass on your Week 38 SFT checkpoint and evaluate preference win-rate with a blind judge prompt.
- **Gold:** Build a synthetic data generation + near-duplicate hash filtering + quality-scoring pipeline.

### Week 40: [Inference Optimization, Quantization & Serving Open Models](weeks/week-40-inference-optimization-quantization-serving/README.md)

- **Topics:** Compute-bound (prefill) vs. memory-bandwidth-bound (decode), quantization (FP16 → INT8 → INT4 / GPTQ / AWQ / GGUF), speculative decoding, serving with vLLM or llama.cpp.
- **DSA & System Design:** KV Cache (memoizing keys/values), PagedAttention (OS virtual-memory paging applied to KV blocks to stop fragmentation), Radix Prefix Caching, and Continuous Batching queue scheduling.
- **Diagram:** Decoding without KV cache (quadratic recompute) vs. with KV cache & PagedAttention block table.
- **Bronze:** Benchmark tokens/sec and VRAM usage of your fine-tuned model in FP16 vs. 4-bit quantized format.
- **Silver:** Serve your model behind an OpenAI-compatible local server (llama.cpp or vLLM) and point ScholarStack at it with zero app-code changes.
- **Gold:** Load-test your self-hosted endpoint (k6/Locust) comparing time-to-first-token (TTFT) and throughput across batch sizes.

### Week 41: [Advanced Custom ML — Cost-Optimal Hybrid AI Systems](weeks/week-41-advanced-custom-ml-cost/README.md)

- **Topics:** Picking the right model for the job (when XGBoost or a tiny encoder beats a 70B LLM), knowledge distillation (LLM teacher → small student), multi-task models, active learning.
- **Design Patterns & System Design:** Model Cascade / Router Pattern (cheap fast classifier handles 80% of traffic; escalates only low-confidence queries to the LLM) and Cost–Latency–Accuracy Pareto Frontier.
- **Diagram:** Teacher-Student Distillation + Production Cascade Router (Query → Fast Classifier → Confidence ≥ 0.85? Return : Escalate to RAG/LLM).
- **Bronze:** Compare latency, cost per 1M requests, and accuracy of a commercial LLM prompt vs. a tiny classical classifier on topic tagging.
- **Silver:** Distill 1,000 LLM-labeled flashcard difficulty scores into a lightweight local model and deploy it inside ScholarStack.
- **Gold:** Implement a Cascade Router + active-learning loop flagging low-confidence queries for human review and periodic retraining.

### Week 42: [Final Capstone — ScholarStack v1.0 & Complete System Design Spec](weeks/week-42-final-capstone-scholarstack-v1/README.md)

- **Topics:** End-to-end architecture review, documentation that gets noticed, communicating trade-offs, open-source polish, ethical AI checklist, continuous learning roadmap.
- **System Design Capstone:** Full HLD + LLD System Design Document with back-of-the-envelope capacity math (QPS, storage, VRAM, token cost), bottlenecks, SPOFs, failure modes, and security review.
- **Diagram:** Complete ScholarStack v1.0 Master Architecture Diagram connecting every layer built across Weeks 1–42.
- **Bronze:** Publish a polished GitHub repo README with architecture diagrams, one-command docker compose up, and demo screenshots/GIF.
- **Silver:** Record a 3-minute demo video walking through a live user flow, a load-test chart, an eval score report, and a custom model prediction.
- **Gold:** Write a 2-page Engineering Postmortem & System Design Spec ("How I Built, Scaled, Evaluated, and Cost-Optimized ScholarStack v1.0") ready for portfolios and internship interviews.

## Cross-cutting index

| Track | Key concepts | Primary weeks |
| --- | --- | --- |
| Data structures and algorithms | Call stack and recursion, Big-O, arrays, hash maps, sliding window, two pointers, heaps, tries, DAG and topological sort, B-trees and B+trees, MapReduce and external sort, LRU cache, token bucket, consistent hashing, HyperLogLog sketches, BPE greedy merge, HNSW and IVF nearest-neighbour search, inverted index and RRF, finite state machines and graph traversal, greedy tree splits, computational-graph autodiff, 2D sliding window, O(n²) attention, top-k and top-p sampling, low-rank factorization, KV cache and radix trees | 2 to 7, 9, 11, 14, 18, 21 to 23, 25 to 27, 29 to 31, 33, 35 to 40 |
| Software design patterns | Strategy, Factory, Repository, Decorator, Iterator, Chain of Responsibility, Producer-Consumer, Facade, Unit of Work, Adapter, Dependency Injection, DTO, Middleware, Observer and Pub-Sub, Test Doubles, Builder, Page Object Model, DLQ and Sidecar, Circuit Breaker, Gateway, Command, Registry, Shadow and Canary, Template Method and Hook, Plugin and LoRA Adapter, Cascade Router | 5 to 8, 10, 12 to 16, 19, 21, 24, 27, 28, 32, 34, 38, 41 |
| System design principles | Client-server, separation of concerns, ACID vs. BASE, polyglot persistence, batch vs. stream, statelessness, pagination, idempotency, defense in depth, cache-aside and backpressure, Little's Law, Amdahl's Law, tail latency, 12-Factor App, blast radius and SPOFs, declarative IaC, zero-downtime migrations, CAP and PACELC, RPO and RTO, golden signals and SLOs, CQRS indexing vs. serving, sandboxing and bounded autonomy, fail-open vs. fail-closed, training-serving skew, GPU memory hierarchy, PagedAttention, cost-latency-accuracy Pareto, full HLD and LLD | 1, 4, 7, 9 to 14, 17 to 22, 24 to 28, 32, 34, 36 to 42 |

## How ScholarStack grows

| Version | Finished in week | What runs end to end |
| --- | --- | --- |
| v0.1 | 8 | Packaged Python CLI flashcard trainer with heap scheduler, trie autocomplete and local JSON persistence |
| v0.2 | 14 | FastAPI REST service with Postgres and MongoDB, Redis LRU cache and rate limits, PySpark analytics |
| v0.3 | 22 | Tested (pytest, E2E, k6), Dockerized, CI/CD, Terraform and AWS multi-region blueprint, Grafana dashboards |
| v0.4 | 28 | Hybrid RAG tutor (BM25 and pgvector), command-gated agent, automated evals and guardrails |
| v0.5 | 35 | Forgetting-curve ML model tracked in MLflow with drift alerts, plus PyTorch experiments |
| v1.0 | 42 | Custom fine-tuned and quantized mini-LLM, cascade router, full HLD and LLD system design spec |
