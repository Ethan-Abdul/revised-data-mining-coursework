<h1>Revised Data Mining & Neural Networks Coursework</h1>

## 📌 Coursework Overview

This repository documents my coursework for the Data Mining & Neural Networks module, bringing together practical data preparation, unsupervised and supervised learning, and neural-network evaluation across two tracks:

`notebook-1` (Retail Analytics):
- **Week 1:** Data cleaning, exploratory data analysis (EDA), and planning for Week 3.
- **Week 3:** Defining the `Site-wide` spending target (`>= 80` unique `StockCode`s) and training Decision Tree, Random Forest, and Gradient-Boosted Tree classifiers to identify site-wide spenders.
- **Week 5:** Selecting the unit of analysis for customer segmentation, building and scaling a feature dataframe, and applying clustering (K-Means and DBSCAN).

`notebook-2` (Heart Failure Mortality Classification):
- **Task 1 (EDA):** Dataset overview, feature selection/removal relative to the target, and statistical analysis (including boxplots and histograms comparing surviving vs. deceased cohorts and sex-based biological marker differences).
- **Task 2 (Model Training & Evaluation):** Train/validation/test splitting, feature scaling, Logistic Regression vs. Multi-Layer Perceptron (MLP) baselines, and comparative evaluation.
- **Task 3 (ReLU vs. Tanh):** Architecture evaluation comparing ReLU and Tanh activation functions, including the 16-neuron Tanh MLP.
- **Task 4 (Final Evaluation):** Test-set evaluation, final model comparisons, and threshold-selection discrepancies.
- **Conclusion & Next Steps:** Final metrics, discussion, planned feature-importance analysis, and final model selection.


### 1. Tree-Based Classification & Retail Segmentation by Clustering (`notebook-1`)
Covers data cleaning, anomaly handling, customer-level feature engineering, clustering, and tree-based classification on the retail transaction dataset (`525,461` raw rows x `8` columns:
- Engineered Features & Target: Uses `recency_days`, `tenure_days`, `total_invoices`, `total_quantity`, `quantity_std`, `mean_quantity`, `total_spend`, `max_spend`, `mean_spend`, and `UK` (`92.01%`) to predict `Site-wide` (`1` if unique `StockCode` count `>= 80`, `0` otherwise). A count cutoff has known ambiguity: single-theme high-volume buyers can cross 80 codes without broad category diversity, whereas cross-domain buyers with `< 80` codes are labelled `0`.
- Tree-Based Model Summary (Test Set):
  - Decision Tree: `[[84, 21], [27, 302]]`, ROC-AUC `0.86`, F1 `0.78`, Accuracy `88.9%`, Log Loss `3.99` (`48` errors).
  - Random Forest: `[[80, 25], [16, 313]]`, ROC-AUC `0.86`, F1 `0.80`, Accuracy `90.6%`, Log Loss `3.41` (`41` errors).
  - Gradient-Boosted Tree: `[[84, 21], [11, 318]]`, ROC-AUC `0.88`, F1 `0.84`, Accuracy `93.0%`, Log Loss `2.66` (`32` errors; strongest across all splits).
- Segments customers into four spending profiles and evaluates how removing one-time buyers shifts cluster sizes and proportions (`N = 4,340` -> `N = 3,095, -1,245` records).

- Customer Segmentation (Clustering): Compares four spending segments with one-time buyers included (`N = 4,340`) versus removed (`N = 3,095`, `-1,245 records`). Removing one-time buyers cuts Inactive / Churned (`Cluster 1`, Blue) most sharply (`-466`, `-6.5 pp`) and lifts Occasional / Frequent Repeat Buyers (`Cluster 2`, Green) to the largest share (`37.7%`, `+6.5 pp`).

- Detailed reports: [results/tree-performance.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-1/tree-performance.md) and [results/cluster-assignment.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-1/cluster-assignment.md).



### 2. Heart Failure Mortality Classification (`notebook-2`)

Evaluates L2-regularised Logistic Regression and three Multi-Layer Perceptron (MLP) variants on the UCI Heart Failure Clinical Records dataset (`n = 299`, `13` columns, `DEATH_EVENT` target; `time` removed to prevent leakage; six non-significant features dropped; `sex` retained only for Logistic Regression). Across all models, original (unscaled) validation thresholds were favoured over `0.95x` scaled thresholds.

| Model | Threshold | ROC AUC |Accuracy | FPR | TPR (Recall) | F1 Score | MCC | Loss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Logistic Regression | 0.252 | 0.738 | 63.33% | 0.400 | 0.700 | 0.560 | 0.283 | 13.216 |
| MLP Log Loss Early-Stopping | 0.265 | 0.749 | 73.33% | 0.300 | 0.800 | 0.667 | 0.472 | 9.612 |
| MLP Partial ROC AUC Early Stopping | 0.355 | 0.679 | 70.00% | 0.175 | 0.450 | 0.500 | 0.293 | 10.813 |
| MLP Tanh Activation | 0.233 | 0.730 | 65.00% | 0.400 | 0.750 | 0.588 | 0.330 | 12.615 |

- Key finding: MLP Log Loss (early-stopping) achieves the strongest overall ROC-AUC (`0.749`), recall (`0.80`) precision (`0.571`), and MCC (`0.472`), while MLP pAUC offers the lowest false-positive rate (`0.175`) at the expense of sensitivity (`0.45`).

- Detailed tables:
  - [results/tables/README.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-2/README.md),
  - [results/tables/final-model-metrics.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-2/final-model-metrics.md),
  - [results/tables/logistic-regression-thresholds.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-2/logistic-regression-thresholds.md),
  - [results/tables/mlp-thresholds.md](https://github.com/Ethan-Abdul/revised-data-mining-coursework/blob/main/results/tables/notebook-2/mlp-thresholds.md).
