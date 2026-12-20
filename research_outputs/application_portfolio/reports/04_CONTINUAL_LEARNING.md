# Project 4 — Continual learning under manufacturing shift

**Status: proposed; no matching implementation or measurements located.** Research question: can an anomaly detector adapt to new batches, cameras or products while preserving performance on earlier conditions and avoiding contamination from undetected defects?

## Literature and method

Continual-learning work on [elastic weight consolidation](https://www.pnas.org/doi/10.1073/pnas.1611835114) and [experience replay](https://arxiv.org/abs/1902.10486) offers baselines for retention. Industrial anomaly detection adds the harder issue that new unlabeled data may contain defects. A guarded update policy should use quality checks, a small reviewed replay set and rollback criteria.

## Architecture

```mermaid
flowchart LR
A[Chronological production stream] --> B[Drift monitor]
B --> C[Review and quarantine]
C --> D[Guarded model update]
E[Old-condition replay and tests] --> D
D --> F[Candidate model]
F --> G[Safety gate and rollback]
```

## Experiment plan

Use chronological batches with camera/product metadata and a fixed final holdout. Compare no update, naive fine-tuning, replay and regularization. Track current-condition AUROC/AUPRO, old-condition retention, false rejects, missed defects, update cost and contamination sensitivity. Ablate review budget, replay size and drift threshold. Freeze the evaluation stream before tuning. Include confidence intervals over batch order and seeds.

## Results and limits

No timestamped production stream, label audit, model update code or experiment exists in the current workspace. Public cross-domain data could support a method pilot, but would not prove a manufacturing shift claim without a real production sequence.
