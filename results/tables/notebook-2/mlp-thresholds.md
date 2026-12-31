# MLP Models - Threshold Evaluation

Validation threshold sweeps and operating-point confusion matrices for the three Multi-Layer Perceptron models (all exclude `sex`). Original validation thresholds were favoured over `0.95x` scaled thresholds.

## 1. MLP Log Loss (Early-Stopping, `AUC = 0.749`)

| Index | Threshold | Accuracy | FPR | TPR (Recall) | F1 Score | Loss | Selected |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.296 | 68.33% | 0.250 | 0.550 | 0.537 | 11.414 | No |
| 1 | 0.265 | 73.33% | 0.300 | 0.800 | 0.667 | 9.612 | Yes |
| 2 | 0.217 | 63.33% | 0.475 | 0.850 | 0.607 | 13.216 | No |

* **Confusion Matrix (`[[TP, FN], [FP, TN]]` at `0.265`):** `[[16, 4], [12, 28]]`
* **Final summary metrics:** Recall `0.80`, Precision `0.571`, MCC `0.472`

## 2. MLP Partial ROC AUC (Early-Stopping, `AUC = 0.679`)

| Index | Threshold | Accuracy | FPR | TPR (Recall) | F1 Score | Loss | Selected |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.371 | 73.33% | 0.125 | 0.450 | 0.529 | 9.612 | No |
| 1 | 0.355 | 70.00% | 0.175 | 0.450 | 0.500 | 10.813 | Yes |
| 2 | 0.319 | 65.00% | 0.300 | 0.550 | 0.512 | 12.615 | No |
| 3 | 0.250 | 50.00% | 0.575 | 0.650 | 0.464 | 18.022 | No |
| 4 | 0.200 | 48.33% | 0.700 | 0.850 | 0.523 | 18.623 | No |

* **Confusion Matrix (`[[TP, FN], [FP, TN]]` at `0.355`):** `[[9, 11], [7, 33]]`
* **Final summary metrics:** Recall `0.45`, Precision `0.562`, MCC `0.293`

## 3. MLP Tanh Activation (`AUC = 0.730`)

| Index | Threshold | Accuracy | FPR | TPR (Recall) | F1 Score | Loss | Selected |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0.288 | 70.00% | 0.225 | 0.550 | 0.550 | 10.813 | No |
| 1 | 0.233 | 65.00% | 0.400 | 0.750 | 0.588 | 12.615 | Yes |
| 2 | 0.214 | 55.00% | 0.600 | 0.850 | 0.557 | 16.220 | No |

* **Confusion Matrix (`[[TP, FN], [FP, TN]]` at `0.233`):** `[[15, 5], [16, 24]]`
* **Final summary metrics:** Recall `0.75`, Precision `0.484`, MCC `0.330`
```[cite: 3, 4]
