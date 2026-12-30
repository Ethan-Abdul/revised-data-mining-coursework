# 1. Tree-Based Models - Data & Feature Engineering Summary

Summary of the retail transaction dataset, data-cleaning rules, anomaly handling, and customer-level feature engineering used before tree-based modelling. Note that no model evaluation tables or confusion matrices were included in the pasted output, so those sections are marked for insertion once exported.

## Dataset Overview

* **Raw shape:** 525,461 rows × 8 columns (`Invoice`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `Price`, `Customer ID`, `Country`)
* **Observation window:** `2009-12-01 07:45:00` to `2010-12-09 20:01:00` (373 days, 12 hours, 16 minutes span)
* **Missingness in raw data:** `Customer ID` has 417,534 non-null entries (107,927 missing, filled as `Unknown` when `Return` was added); `Description` has 522,533 non-null entries
* **Raw numeric ranges:** `Quantity` from `-9600` to `19152` (mean `10.34`, std `107.42`); `Price` from `-53594.36` to `25111.09` (mean `4.69`, std `146.13`)
* **Post-cleaning line-item shape:** 521,771 rows × 10 columns (adding `Return` and `ProductAmount`), further filtered to 520,190 rows after removing non-product/adjustment entries
* **Customer-level aggregation:** 4,341 raw customer IDs in recency/tenure tables; 4,340 customers in final feature tables (`UK`: 92.01% = `1`, 7.99% = `0`; `unique_stock_codes` mean `63.40`, median `38`, max `1,748`)

## Cleaning & Anomaly Handling

| Step / Category | Observed Signal | Action / Notes |
| --- | --- | --- |
| **Returns & types** | `InvoiceDate` parsed to `datetime64[ns]`; `Return` binary flag added | Negative quantities/credits (`C...` invoices) tracked alongside positive sales |
| **Bad-debt adjustments** | `StockCode` `B` (`Adjust bad debt`, e.g., `-53594.36`, `-44031.79`, `-38925.87`) | Flagged as accounting adjustments rather than product demand |
| **Zero-price / missing descriptions** | 3,687 rows with `Price == 0.0` (`Return`: 2,121 `1`s, 1,566 `0`s; only 25 rows / 0.68% have `Customer ID`) | High missing/unattributed rate; kept out of clean customer spend |
| **Postage & fees** | `DOT` (376), `POST` (26), `AMAZONFEE` (8), `C2` (136) | Non-merchandise charges/carriage separated from core basket metrics |
| **Manual & bank charges** | `M` (339, mean price `632.44`), `BANK CHARGES` (25/38 depending on filter, 65 in return/fee slice) | Isolated to prevent distortion of unit-price distributions |
| **Staff adjustments** | `ADJUST` (67), `ADJUST2` (3), `D` (Discount, 100), `S` (SAMPLES, 41) | Audited before final 520,190-row subset |

## Engineered Features (Customer Level)

* **Temporal:** `latest_invoice_date`, `first_invoice_date`, `recency_days`, `tenure_days`
* **Volume & basket:** `total_invoices`, `total_quantity`, `quantity_std`, `mean_quantity`, `total_spend`, `max_spend`, `mean_spend`
* **Assortment & geography:** `unique_stock_codes`, `UK` indicator, `Site-wide` indicator (multi-country customers noted, e.g., `12417.0`, `12422.0`, `12423.0`, `12431.0`, `12745.0`)

## Model Evaluations (Pending Export)

* Add the training, validation, and testing tables (confusion matrices, ROC-AUC, F1, accuracy, and log loss) for your tree-based models here once generated, for example, `results/tree-model-evaluations.md`.



# 2. Dataset Overview - Heart Failure Clinical Records

This document records the schema, correlation findings, feature-selection rules, and governance boundaries for the heart failure mortality cohort used in `heart-failure-mortality-mlp`. The dataset is sourced from the UCI Machine Learning Repository: [Heart Failure Clinical Records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

## Structure & Shape

* **Dimensions:** 299 patient records × 13 columns (12 clinical/follow-up features plus 1 target)
* **Feature groups:** 5 binary categorical variables, 5 discrete numerical variables, 2 continuous numerical variables, and 1 binary target (`DEATH_EVENT`)
* **Class balance:** Approximately 67.9% surviving and 32.1% deceased across the cohort

## Schema

| Column | Type | Linear Correlation with `DEATH_EVENT` | Description & Notes |
| --- | --- | --- | --- |
| `anaemia` | Binary categorical | 0.07 | Fewer red blood cells than normal or insufficient haemoglobin |
| `diabetes` | Binary categorical | -0.00 | Elevated blood glucose from insufficient insulin production or utilisation |
| `high_blood_pressure` | Binary categorical | 0.08 | Persistently elevated arterial pressure increasing cardiac workload |
| `sex` | Binary categorical | -0.00 | Biological sex (male or female); used for Logistic Regression only |
| `smoking` | Binary categorical | -0.01 | Smoker or non-smoker status |
| `age` | Discrete numerical | 0.25 | Patient age in years |
| `creatinine_phosphokinase` | Discrete numerical | 0.06 | Blood CPK enzyme level (mcg/L), involved in creatine/ATP energy buffering |
| `ejection_fraction` | Discrete numerical | -0.27 | Percentage of blood pumped out of the left ventricle per beat (normal reference range: 52–74%) |
| `serum_sodium` | Discrete numerical | -0.20 | Blood serum sodium concentration (mEq/L) |
| `time` | Discrete numerical | -0.53 | Follow-up period in days; excluded due to target data leakage |
| `platelets` | Continuous numerical | -0.05 | Blood platelet count (kiloplatelets/mL) for clotting |
| `serum_creatinine` | Continuous numerical | 0.29 | Blood serum creatinine level (mEq/L) from muscle/creatine breakdown |
| `DEATH_EVENT` | Target (binary) | 1.00 | Whether the patient died during the follow-up period |

## Correlation Highlights (Figure 2)

* **Negligible correlation:** `sex` (-0.00), `smoking` (-0.01), and `diabetes` (-0.00)
* **Very weak correlation:** `platelets` (-0.05), `creatinine_phosphokinase` (0.06), `anaemia` (0.07), and `high_blood_pressure` (0.08)
* **Weak-to-moderate correlation:** `serum_sodium` (-0.20), `age` (0.25), `ejection_fraction` (-0.27), and `serum_creatinine` (0.29)
* **Stronger negative correlation:** `time` (-0.53), reflecting follow-up duration rather than a baseline risk factor

## Feature Selection & Model-Specific Rules

* **Leakage removal:** `time` is removed before modelling because follow-up duration leaks outcome timing rather than acting as a baseline predictor.
* **Non-significant column drop:** `high_blood_pressure`, `anaemia`, `platelets`, `creatinine_phosphokinase`, `smoking`, and `diabetes` are dropped due to no significant differences between surviving and deceased groups:
  ```python
  df = df.drop(columns=[
      'high_blood_pressure', 'anaemia', 'platelets',
      'creatinine_phosphokinase', 'smoking', 'diabetes'
  ])
