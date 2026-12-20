# Research internship statement — draft

My research interest is reliable visual intelligence for industrial settings where defects are rare and operating conditions change. I am especially interested in how a model's ranking score translates into a safe decision threshold, and how that decision should adapt when labels, compute and sensing are limited.

In my DefectVision study, I implemented and compared PatchCore and EfficientAD on the three official KolektorSDD folds. I prepared group-aware splits, removed exact duplicates, calibrated thresholds on normal validation images and evaluated detection, localization and batch-one CPU inference. The outcome was instructive: PatchCore's image AUROC ranged from 0.755 to 0.877, but its selected operating points still missed multiple defects; EfficientAD missed nearly all defects at its selected thresholds. I learned to distinguish ranking performance from the error rates that matter in inspection, and to report limitations rather than turn a benchmark into a deployment claim.

In a separate paired RGB/3D pilot, I evaluated four frozen baselines on two MVTec 3D-AD categories. Late fusion improved image-score AUROC on Cookie, but RGB alone remained strongest for official localization AU-PRO in both Cookie and Cable Gland. That result motivates a focused internship question: when does geometry add useful evidence, and how can fusion avoid degrading localization?

I now want to study a unified question: how can anomaly detectors maintain reliable decisions with scarce defect labels and changing cameras, batches, compute availability and sensor quality? I plan to investigate few-shot support, calibrated edge-cloud routing, guarded continual updates and multimodal fusion as connected parts of this problem. My first priority is a clean, independently reproducible evaluation with uncertainty estimates and strong baselines; only then would I claim a novel method or practical improvement.

I am seeking a research internship as soon as available, with flexible duration. At [institution], I hope to work with [faculty member] on [specific overlap supported by a recent paper or lab project]. [Add a concrete reason for this lab and an achievable internship deliverable.] My longer-term goal is to build industrial AI systems whose failure modes are measured, explainable and operationally useful.

**Before submission:** insert verified education and preparation, one faculty-specific paragraph, internship fit, and personal motivation in your own voice. This draft does not invent academic history.
