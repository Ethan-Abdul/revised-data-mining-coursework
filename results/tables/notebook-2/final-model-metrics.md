# Final Model Evaluation Metrics

Operating-point performance across the heart failure mortality cohort (`n = 299`, UCI Heart Failure Clinical Records, `DEATH_EVENT` target). Original (unscaled) validation thresholds were favoured over `0.95x` scaled thresholds across all models.

## Summary Table

| Model | ROC-AUC | Chosen Threshold | Recall (TPR) | Precision | FPR | MCC | Confusion Matrix (`[[TP, FN], [FP, TN]]`) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Logistic Regression** | 0.738 | 0.2515 | 0.70 | 0.467 | 0.400 | 0.283 | `[[14, 6], [16, 24]]` | Retains `sex`; test-set confusion matrix from sweep log |
| **MLP Log Loss (early-stopping)** | 0.749 | 0.265 | 0.80 | 0.571 | 0.300 | 0.472 | `[[16, 4], [12, 28]]` | Strongest overall ROC-AUC, recall, precision, and MCC; excludes `sex` |
| **MLP pAUC (early-stopping)** | 0.679 | 0.355 | 0.45 | 0.562 | 0.175 | 0.293 | `[[9, 11], [7, 33]]` | Lowest FPR (`0.175`) and highest TN (`33`), but low sensitivity; excludes `sex` |
| **MLP Tanh** | 0.730 | 0.233 | 0.75 | 0.484 | 0.400 | 0.330 | `[[15, 5], [16, 24]]` | Moderate sensitivity with higher false-alarm rate; excludes `sex` |
