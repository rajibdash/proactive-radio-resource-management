# Goal-Oriented Proactive Radio Resource Management

This repository documents and provides a small, auditable implementation scaffold for the paper **“Goal-oriented probabilistic forecasting for dynamic PRB allocation in 5G networks”** by Oier Larumbe-Lizarraga, Roberto Pereira, and Cristian J. Vaca-Rubio.

The source paper is preserved at [`2609.17297v2.pdf`](./2609.17297v2.pdf). The paper proposes probabilistic traffic forecasting for dynamic 5G physical resource block (PRB) allocation, with training and decisions aligned to asymmetric operational costs: under-provisioning can degrade service, while over-provisioning wastes capacity. The paper specifically discusses DeepAR and Temporal Fusion Transformer (TFT) models trained with pinball loss and selection of an allocation quantile from an operator cost matrix. citeturn0academia12

## Repository status

This is a **research documentation and implementation scaffold**, not a claim of a complete reproduction. The paper's public abstract does not specify all dataset fields, forecast horizon, hyperparameters, cost values, or reported numerical tables; those details remain marked as unspecified rather than invented.

## Layout

```text
.
├── 2609.17297v2.pdf          # Original paper; intentionally preserved
├── README.md
├── docs/
│   ├── paper-summary.md      # Section-aware technical summary
│   └── IMPLEMENTATION_STATUS.md
├── configs/
│   └── example.yaml
├── src/
│   ├── ml/
│   │   ├── __init__.py
│   │   └── decision.py       # Quantile and asymmetric-cost utilities
│   └── cpp/
│       ├── prb_allocator.hpp
│       └── prb_allocator.cpp
├── tests/
│   └── test_decision.py
├── requirements.txt
└── .gitignore
```

## Core decision rule

For a forecast random variable \(D\), under-provisioning cost \(c_u\), and over-provisioning cost \(c_o\), the continuous newsvendor decision uses the target quantile

\[
q^* = \frac{c_u}{c_u + c_o}.
\]

The implementation exposes this rule as a transparent utility. The actual paper-specific cost matrix and selected operating point must be supplied by an operator or extracted from the full experimental section; no numeric cost values are assumed here.

## Quick start

```bash
python -m pip install -r requirements.txt
python -m pytest
```

The Python module is dependency-light and can be used independently:

```python
from src.ml.decision import optimal_quantile, allocate_from_quantiles

q = optimal_quantile(9.0, 1.0)       # 0.9
allocation = allocate_from_quantiles([0.4, 0.8, 1.2], q=0.9)
```

## Paper-derived workflow

1. Collect beam-level 5G traffic/resource observations.
2. Prepare temporal features and train a probabilistic forecaster.
3. Produce a predictive distribution or quantiles for future demand.
4. Convert the operator's asymmetric cost matrix into an allocation quantile.
5. Allocate PRBs using that quantile, subject to system capacity and policy constraints.
6. Evaluate both forecast quality/calibration and operational cost.

The paper reports evaluation on a real beam-level 5G traffic dataset and states that the goal-oriented approach lowers operational cost against MSE-trained baselines while preserving calibrated uncertainty; exact values are documented only when available in the source material. citeturn0academia12

## Citation

```bibtex
@misc{larumbe2026goaloriented,
  title        = {Goal-oriented probabilistic forecasting for dynamic PRB allocation in 5G networks},
  author       = {Larumbe-Lizarraga, Oier and Pereira, Roberto and Vaca-Rubio, Cristian J.},
  year         = {2026},
  eprint       = {2609.17297},
  archivePrefix= {arXiv}
}
```

See [`docs/paper-summary.md`](./docs/paper-summary.md) for the detailed, conservative summary and [`docs/IMPLEMENTATION_STATUS.md`](./docs/IMPLEMENTATION_STATUS.md) for what is implemented versus still unspecified.
