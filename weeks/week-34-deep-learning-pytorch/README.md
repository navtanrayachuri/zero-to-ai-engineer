# Week 34: Deep Learning with PyTorch

Phase 5 · Math, Classical ML & Deep Learning · about 8 to 10 hours

[← Week 33](../week-33-neural-networks-autograd-scratch/README.md) · [Week 35 →](../week-35-cnns-sequence-models-multimodal/README.md)

## What you'll learn

Tensors, GPU/device management, autograd, nn.Module, Dataset & DataLoader, training/val loops, LR schedulers, dropout, LayerNorm/BatchNorm, mixed precision, checkpointing.

## Where DSA, design patterns and system design show up

- **Design Patterns & System Design:** Template Method (nn.Module.forward), Observer/Hook (register_forward_hook), and Memory Hierarchy awareness (Disk → CPU RAM → GPU HBM).

## The picture

```mermaid
flowchart LR
  subgraph s1["Standard PyTorch training loop"]
  n1["zero_grad"]
  n2["Forward"]
  n1 --> n2
  n3["Loss"]
  n2 --> n3
  n4["backward"]
  n3 --> n4
  n5["Clip Grads"]
  n4 --> n5
  n6["optimizer.step"]
  n5 --> n6
  end
  n7["CPU-to-GPU pipeline"]
```

Source: [`diagram.mmd`](diagram.mmd). Redraw it on paper from memory at the end of the week.

## How to work through the week

1. The runnable walkthrough (`lesson.py`) for this week is coming soon. Start with the topics and the official docs linked from the roadmap.
2. Do the challenges in order. Bronze is a guided warm-up, Silver is an independent build, Gold is a stretch for your portfolio.
3. Automated tests for this week are coming soon.
4. Write a journal entry each study day in [`journal/`](../../journal/README.md) and tick the week in [`PROGRESS.md`](../../PROGRESS.md).

| Level | Time | Challenge |
| --- | --- | --- |
| [Bronze](challenges/bronze.md) | about 30 min | Re-implement Week 33's MLP using nn.Module and DataLoader, confirming matching accuracy. |
| [Silver](challenges/silver.md) | 60 to 90 min | Train a small image classifier (Fashion-MNIST) with checkpointing, early stopping, and learning-curve logging. |
| [Gold](challenges/gold.md) | about 2 hours | Attach a forward hook to inspect activation norms, add torch.amp mixed precision + gradient clipping, and benchmark pinned-memory throughput. |
