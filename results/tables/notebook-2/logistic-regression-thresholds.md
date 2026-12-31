# Logistic Regression - Threshold Evaluation

Validation threshold sweep and chosen operating point (`0.2515`, displayed as `0.252` in the confusion-matrix header) for the L2-regularised Logistic Regression baseline (`C = 1.0`, `AUC = 0.738`, retains `sex`). Original validation thresholds were favoured over `0.95x` scaled thresholds.

## Validation Threshold Sweep

| Index | Threshold | Accuracy | FPR | TPR (Recall) | F1 Score | Loss | Selected |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.269 | 66.67% | 0.350 | 0.700 | 0.583 | 12.015 | No |
| 1 | 0.252 | 63.33% | 0.400 | 0.700 | 0.560 | 13.216 | Yes |
| 2 | 0.234 | 61.67% | 0.450 | 0.750 | 0.566 | 13.817 | No |
| 3 | 0.221 | 63.33% | 0.475 | 0.850 | 0.607 | 13.216 | No |

## Operating-Point Confusion Matrix

* **Threshold:** `0.2515` (logged as `0.252` on the testing set)
* **Confusion Matrix (`[[TP, FN], [FP, TN]]`):** `[[14, 6], [16, 24]]`
* **Final summary metrics:** Recall `0.70`, Precision `0.467`, MCC `0.283`
