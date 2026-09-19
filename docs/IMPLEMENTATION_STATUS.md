# Implementation status

## Implemented

- Source PDF preserved at the repository root.
- Paper-oriented README and technical summary.
- Asymmetric under/over-provisioning cost function.
- Cost-derived quantile calculation with validation.
- Quantile-based allocation helper with optional capacity clipping.
- Equivalent small C++ allocator component.
- Unit tests for the implemented decision logic.

## Not implemented

- DeepAR training.
- Temporal Fusion Transformer training.
- Dataset download or ingestion.
- 5G/O-RAN telemetry adapters.
- PRB-to-throughput or modulation/coding conversion.
- Scheduler integration, radio constraints, and closed-loop control.
- Paper-specific benchmark reproduction.

## Deliberately unspecified

The repository does not invent the paper's dataset name, data schema, forecast horizon, cost matrix values, model hyperparameters, hardware, random seeds, or numerical result tables. These should be added only after verifying the corresponding full-paper sections.

## Extension plan

1. Add a versioned dataset adapter under `src/ml/data/` once the dataset license and schema are known.
2. Add DeepAR/TFT training entry points under `src/ml/models/` using the paper's exact settings.
3. Add calibration and operational-cost evaluation under `src/ml/evaluation/`.
4. Connect the Python forecast service to the C++ allocator through a documented API or file/IPC contract.
5. Add integration tests using synthetic, clearly labeled demand traces.
