# Project 2 — Few-shot industrial anomaly detection

**Status: proposed; no implementation or measured result located.** Research question: can a small number of labeled defect examples improve detection of rare defect types without losing sensitivity to unknown defects?

## Literature and hypothesis

Normal-only methods such as [PatchCore](https://openaccess.thecvf.com/content/CVPR2022/html/Roth_Towards_Total_Recall_in_Industrial_Anomaly_Detection_CVPR_2022_paper.html) provide a strong baseline. [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) defines a common industrial benchmark. A supervised few-shot branch may improve known-defect discrimination, but it can overfit tiny support sets. The contribution would be a carefully calibrated hybrid score and evidence of generalization to unseen defect classes.

## Architecture

```mermaid
flowchart LR
A[Image] --> B[Shared visual encoder]
B --> C[Normal memory distance]
B --> D[Defect support prototypes]
C --> E[Calibrated hybrid score]
D --> E
E --> F[Anomaly map and decision]
```

## Method and experiment plan

Construct support sets with 1, 2, 5 and 10 labeled defect images per type from training groups only. Keep products, batches and test defects separate. Compare normal-only PatchCore, nearest-prototype few-shot classifier, supervised fine-tuning, and the proposed hybrid under identical encoders and budgets. Repeat support sampling with multiple seeds. Evaluate image AUROC, pixel AUPRO, missed-defect rate at a preselected false-reject limit, calibration error and inference cost. Include unseen-defect evaluation and a support-label noise ablation. Have a second annotator review a stratified mask sample; log permission and provenance.

## Results and limits

No dataset manifest, support split, implementation, saved predictions or measurements were found. All performance claims are pending. Primary risks are label leakage through similar products, unstable estimates from few positive samples, and known-defect improvement at the expense of novel-defect recall.
