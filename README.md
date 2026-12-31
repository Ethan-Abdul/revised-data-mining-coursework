<h1>Project Overview</h1>



<h2> 1. Tree-Based Classification & Retail Segmentation (`notebook-1`) </h2>
Covers data cleaning, anomaly handling, customer-level feature engineering, clustering, and tree-based classification on the retail transaction dataset (525,461 raw rows x 8 columns, 2009-12-01 to 2010-12-09; 521,771 valid line items; 520,190 after removing non-product fees and adjustments such as ADJUST, ADJUST2, B, D, S, M, DOT, POST, BANK CHARGES, AMAZONFEE, and C2; 4,340 customers in the final feature set).
- Engineered Features & Target: Uses recency_days, tenure_days, total_invoices, total_quantity, quantity_std, mean_quantity, total_spend, max_spend, mean_spend, and UK (92.01%) to predict Site-wide (1 if unique StockCode count >= 80, 0 otherwise). A count cutoff has known ambiguity: single-theme high-volume buyers can cross 80 codes without broad category diversity, whereas cross-domain buyers with < 80 codes are labelled 0.



- Segments customers into four spending profiles and evaluates how removing one-time buyers shifts cluster sizes and proportions (N = 4,340 -> N = 3,095, -1,245 records).

| Cluster | Spending Type | Colour | With One-Time Buyers (`N = 4,340`) | Without One-Time Buyers (`N = 3,095`) | Shift |
| --- | --- | --- | --- | --- | --- |
| 0 | Very Active Loyal Customers | Yellow |812 (18.7%) |605 (19.5%) |-207 (+0.8 pp) |
| 1 | Inactive / Churned | Blue | 922 (21.2%) | 456 (14.7%) | -466 (-6.5 pp) |
| 2 | Occasional / Frequent Repeat Buyers | Green | 353 (31.2%) | 166 (37.7%) |-187 (+6.5 pp) |
| 3 | Active New Spenders | Purple | 253 (28.9%) | 868 (28.0%) | -385 (-0.9 pp) |

- Key finding: Removing one-time buyers disproportionately reduces the Inactive / Churned cluster (-466, -6.5 pp) and shifts Occasional / Frequent Repeat Buyers to the largest segment (37.7%, +6.5 pp).

- Full centres and tables are recorded in results/cluster-assignment.md.

<h2> Tree-Based Classification (`notebook-1`) </h2>




<h2> 2. Heart Failure Mortality Classification (`notebook-2`) </h2>

| Model | Threshold | ROC AUC |Accuracy | FPR | TPR (Recall) | F1 Score | MCC | Loss |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Logistic Regression | 0.252 | 0.738 | 63.33% | 0.400 | 0.700 | 0.560 | 0.283 | 13.216 |
| MLP Log Loss Early-Stopping | 0.265 | 0.749 | 73.33% | 0.300 | 0.800 | 0.667 | 0.472 | 9.612 |
| MLP Partial ROC AUC Early Stopping | 0.355 | 0.679 | 70.00% | 0.175 | 0.450 | 0.500 | 0.293 | 10.813 |
| MLP Tanh Activation | 0.233 | 0.730 | 65.00% | 0.400 | 0.750 | 0.588 | 0.330 | 12.615 |
