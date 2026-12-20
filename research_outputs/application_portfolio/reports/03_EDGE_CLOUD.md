# Project 3 — Adaptive edge-cloud inference

**Status: proposed; no matching implementation or measurements located.** Research question: when should an inspection system decide locally, abstain, or send an image to a stronger cloud model under bandwidth, latency, privacy and cost constraints?

## Literature and method

The design extends selective prediction and model cascading: an edge detector scores each image, an uncertainty/calibration layer determines whether to accept its decision, and a router sends ambiguous cases to a cloud model. [BranchyNet](https://arxiv.org/abs/1709.01686) motivates early exits; [SelectiveNet](https://proceedings.mlr.press/v97/geifman19a.html) motivates risk-coverage evaluation. The original contribution would be a production-shift-aware routing policy with an explicit missed-defect constraint, not merely a two-model demo.

## Architecture

```mermaid
flowchart LR
A[Camera] --> B[Edge model]
B --> C[Calibrated confidence and network state]
C -->|confident| D[Local decision]
C -->|uncertain and allowed| E[Encrypted cloud request]
E --> F[Cloud model]
F --> G[Decision and audit log]
C -->|offline| H[Abstain or human review]
```

## Experiment plan

Benchmark edge-only, cloud-only, fixed-threshold cascade, and adaptive router on one frozen split. Measure end-to-end p50/p95 latency including transfer, bytes sent, cost, energy, coverage, false rejection and missed defects. Sweep bandwidth, outage, model drift and privacy rules. Choose thresholds on validation only; show risk-coverage curves. Test on actual edge hardware and a documented cloud endpoint, with clocks synchronized and all run settings saved.

## Results and limits

No edge hardware trace, network trace, endpoint, code or measured routing result is available. Cloud upload may be prohibited by factory agreements. An offline safe fallback and data retention policy are required before a real deployment claim.
