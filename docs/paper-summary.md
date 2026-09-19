# Paper summary

## Bibliographic record

- **Title:** Goal-oriented probabilistic forecasting for dynamic PRB allocation in 5G networks
- **Authors:** Oier Larumbe-Lizarraga, Roberto Pereira, Cristian J. Vaca-Rubio
- **Identifier:** arXiv:2609.17297; repository copy: `2609.17297v2.pdf`
- **Submission date shown by arXiv metadata:** September 15, 2026. citeturn0academia12
- **Research areas:** signal processing/wireless communications and machine learning/time-series forecasting. citeturn0search0

## Abstract-level contribution

The paper addresses dynamic allocation of 5G physical resource blocks (PRBs) when future traffic demand is uncertain. Its central observation is that symmetric predictive losses such as MAE or RMSE do not directly encode the unequal consequences of under-provisioning and over-provisioning. It proposes a goal-oriented probabilistic forecasting framework that connects model training and the downstream allocation decision through an operator cost matrix. DeepAR and Temporal Fusion Transformer (TFT) are trained with pinball loss, and an allocation quantile is derived from the cost asymmetry. The evaluation uses real beam-level 5G traffic data and reports lower operational cost than MSE-trained baselines while retaining calibrated uncertainty estimates. citeturn0academia12

## Problem formulation

Let \(D_{t+h}\) denote future demand at a beam and forecast horizon \(h\). A point forecast minimizes an error statistic, but the allocator needs a decision \(a\) that trades off:

- **Under-provisioning:** \(a < D_{t+h}\), associated with service degradation or unmet demand.
- **Over-provisioning:** \(a > D_{t+h}\), associated with unused capacity or inefficiency.

The general asymmetric cost can be represented as:

\[
C(a,D) = c_u(D-a)^+ + c_o(a-D)^+,
\]

where \((x)^+=\max(x,0)\), \(c_u\) is the under-provisioning cost, and \(c_o\) is the over-provisioning cost. The continuous optimum is the cost-weighted quantile:

\[
q^* = c_u/(c_u+c_o).
\]

This equation is an implementation-level expression of the decision-theoretic idea described in the abstract. The exact paper cost matrix, constraints, and any discretization of PRBs must be taken from the full paper before claiming a reproduction.

## Proposed models and loss

The paper names two probabilistic forecasting architectures:

- **DeepAR:** an autoregressive probabilistic forecasting model.
- **Temporal Fusion Transformer (TFT):** a sequence model designed for forecasting with temporal/contextual covariates.

The named objective is **pinball loss**. For target \(y\), prediction \(\hat y_q\), and quantile \(q\in(0,1)\):

\[
L_q(y,\hat y_q)=
\begin{cases}
q(y-\hat y_q), & y\ge \hat y_q,\\
(1-q)(\hat y_q-y), & y<\hat y_q.
\end{cases}
\]

The important design choice is that the forecast quantile is selected for the operating cost, rather than selected solely because it minimizes a symmetric average error.

## End-to-end architecture

```text
beam-level traffic history + covariates
                    │
                    ▼
          temporal preprocessing
                    │
                    ▼
        DeepAR or TFT probabilistic model
                    │
                    ▼
      predictive distribution / quantile forecast
                    │
       operator cost matrix → target quantile
                    │
                    ▼
          dynamic PRB allocation decision
                    │
                    ▼
   service reliability, capacity use, and cost metrics
```

## Data and preprocessing

The paper states that evaluation uses a **real beam-level 5G traffic dataset**. The following are not specified in the accessible abstract and must not be invented:

- dataset name, provider, license, and download URL;
- exact beam/cell count and sampling interval;
- traffic unit and target definition;
- forecast horizon and context length;
- missing-value, outlier, scaling, and train/validation/test procedures;
- covariates used by DeepAR or TFT.

The repository therefore contains configuration placeholders rather than fake data or fabricated preprocessing claims.

## Evaluation claims

The paper's abstract states three outcome-level claims:

1. The proposed goal-oriented framework reduces operational cost relative to MSE-trained baselines.
2. It maintains calibrated uncertainty estimates.
3. It explicitly balances service reliability and resource efficiency.

Exact tables, confidence intervals, statistical tests, baseline names beyond MSE-trained baselines, and numerical improvements should be copied from the PDF's results section before being added to this repository.

## Limitations and reproducibility boundaries

This repository does not claim to reproduce the paper because the source dataset, complete hyperparameters, trained checkpoints, and full experimental tables are not included here. The implementation currently provides only the auditable asymmetric-cost decision layer and a C++ equivalent for integration into a scheduler. DeepAR/TFT training and 5G telemetry ingestion remain planned interfaces.

## Related context

Earlier work by overlapping authors studied probabilistic PRB-load forecasting for sustainable O-RAN and highlighted the trade-off between percentile selection, over-provisioning, under-provisioning, and power savings. That work is related context, not evidence for numerical results in this paper. citeturn0academia13
