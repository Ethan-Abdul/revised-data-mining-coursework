# Evaluation Tables

Tabular summaries of validation threshold sweeps, operating-point confusion matrices, and final mortality-prediction metrics for `revised-coursework-notebook-2.ipynb`.

## Files

| File | Contents |
| --- | --- |
| `final-model-metrics.md` | Cross-model comparison table, ROC-AUC values, and confusion matrices at chosen thresholds |
| `logistic-regression-thresholds.md` | Logistic Regression (`L2`, `C = 1.0`, includes `sex`) validation sweep and test confusion matrix |
| `mlp-thresholds.md` | Threshold sweeps and confusion matrices for MLP Log Loss, MLP pAUC, and MLP Tanh (excludes `sex`) |

## Threshold Policy & Notes

* **Policy:** Original (unscaled) validation thresholds were favoured over scaled (`0.95x`) thresholds across all models.
* **Source log labels:** In the raw notebook output, the confusion-matrix headers for the two early-stopping MLP variants were swapped (`MLP pAUC` printed under `Multi-Layer Perceptron Log Loss early-stopping` and `MLP Log Loss` under `Multi-Layer Perceptron Partial ROC AUC early-stopping`). The tables below align each matrix to its matching threshold (`0.265` for MLP Log Loss; `0.355` for MLP pAUC).
