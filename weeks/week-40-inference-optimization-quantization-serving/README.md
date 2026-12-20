# Week 40: Inference Optimization, Quantization & Serving Open Models

Phase 6 · Building, Fine-Tuning & Scaling Custom AI/ML Models · about 8 to 10 hours

[← Week 39](../week-39-alignment-preference-tuning-dpo/README.md) · [Week 41 →](../week-41-advanced-custom-ml-cost/README.md)

## What you'll learn

Compute-bound (prefill) vs. memory-bandwidth-bound (decode), quantization (FP16 → INT8 → INT4 / GPTQ / AWQ / GGUF), speculative decoding, serving with vLLM or llama.cpp.

## Where DSA, design patterns and system design show up

- **DSA & System Design:** KV Cache (memoizing keys/values), PagedAttention (OS virtual-memory paging applied to KV blocks to stop fragmentation), Radix Prefix Caching, and Continuous Batching queue scheduling.

## The picture

```mermaid
flowchart LR
  n1["Decoding without KV cache (quadratic recompute)"]
  n2["with KV cache & PagedAttention block table"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Benchmark tokens/sec and VRAM usage of your fine-tuned model in FP16 vs. 4-bit quantized format. |
| [Silver](challenges/silver.md) | 60 to 90 min | Serve your model behind an OpenAI-compatible local server (llama.cpp or vLLM) and point ScholarStack at it with zero app-code changes. |
| [Gold](challenges/gold.md) | about 2 hours | Load-test your self-hosted endpoint (k6/Locust) comparing time-to-first-token (TTFT) and throughput across batch sizes. |
