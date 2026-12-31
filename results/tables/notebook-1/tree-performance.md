# Tree-Based Models - Evaluation & Comparison

Performance summary across training, validation, and testing splits for the Decision Tree, Random Forest, and Gradient-Boosted Tree models.

## Model Evaluation Tables

| Model | Subset | Confusion Matrix (`[[TP, FN], [FP, TN]]`) | ROC-AUC | F1 Score | Accuracy | Log Loss |
| --- | --- | --- | --- | --- | --- | --- |
| **Decision Tree** | Training | `[[694, 167], [164, 2447]]` | 0.87 | 0.81 | 90.5% | 3.44 |
| **Decision Tree** | Validation | `[[87, 23], [31, 293]]` | 0.85 | 0.76 | 87.6% | 4.48 |
| **Decision Tree** | Testing | `[[84, 21], [27, 302]]` | 0.86 | 0.78 | 88.9% | 3.99 |
| **Random Forest** | Training | `[[624, 237], [119, 2492]]` | 0.84 | 0.78 | 89.7% | 3.70 |
| **Random Forest** | Validation | `[[75, 35], [20, 304]]` | 0.81 | 0.73 | 87.3% | 4.57 |
| **Random Forest** | Testing | `[[80, 25], [16, 313]]` | 0.86 | 0.80 | 90.6% | 3.41 |
| **GBoosted Tree** | Training | `[[678, 183], [94, 2517]]` | 0.88 | 0.83 | 92.0% | 2.88 |
| **GBoosted Tree** | Validation | `[[86, 24], [21, 303]]` | 0.86 | 0.79 | 90.0% | 3.74 |
| **GBoosted Tree** | Testing | `[[84, 21], [11, 318]]` | 0.88 | 0.84 | 93.0% | 2.66 |

## Model Comparison

| Model | Test Misclassifications (`FN + FP`) | Test Precision | Test Recall | Generalisation Notes |
| --- | --- | --- | --- | --- |
| **Decision Tree** | 48 (`21 + 27`) | 0.76 | 0.80 | Matches GBT on positive capture (`TP = 84`, `FN = 21`) but generates the most false alarms and the highest test Log Loss (3.99), reflecting overconfident errors. |
| **Random Forest** | 41 (`25 + 16`) | 0.83 | 0.76 | Bagging cuts false positives from 27 to 16 (`TN = 313`), lifting test accuracy to 90.6% and lowering Log Loss to 3.41, at the cost of lower recall (`TP = 80`, `FN = 25`). |
| **GBoosted Tree** | 32 (`21 + 11`) | 0.88 | 0.80 | Best across every metric and split; preserves high positive capture while cutting false positives to 11 (`TN = 318`) and reducing test Log Loss to 2.66. |

## Key Findings

* **Decision Tree (least competitive overall):** Records the most test errors (48 total), the lowest test accuracy (88.9%), and the highest test Log Loss (3.99). Validation accuracy drops to 87.6% with Log Loss rising to 4.48.
* **Random Forest (middle ground):** Improves precision and overall test accuracy (90.6%, F1 = 0.80, ROC-AUC = 0.86) by curbing false positives relative to a single tree, though recall drops to 0.76 and validation performance is the softest of the three (87.3% accuracy, 0.81 ROC-AUC, 4.57 Log Loss).
* **Gradient-Boosted Tree (strongest overall):** Achieves the fewest test misclassifications (32 total) and leads across ROC-AUC (0.88 test / 0.86 val / 0.88 train), F1 (0.84 test / 0.79 val / 0.83 train), accuracy (93.0% test / 90.0% val / 92.0% train), and Log Loss (2.66 test / 3.74 val / 2.88 train), showing the strongest calibration and generalisation on unseen data.
