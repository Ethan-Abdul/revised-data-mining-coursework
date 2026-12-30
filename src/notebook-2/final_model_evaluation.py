def final_model_evaluation(probs, thresholds, model_names):
    print("|================================================================|")
    print("|                 FINAL MODEL EVALUATION METRICS                 |")
    print("|===================|===========|==========|===========|=========|")
    print("|       Model       | Threshold |  Recall  | Precision |   MCC   |")
    print("|===================|===========|==========|===========|=========|")
    for i, prob in enumerate(probs):
        print(f"|   {model_names[i]:<15} |   {thresholds[i]:<7} |   {recall_score(y_test, (prob > thresholds[i]).astype(int)):.2f}   |   {precision_score(y_test, (prob > thresholds[i]).astype(int)):.3f}   |  {matthews_corrcoef(y_test, (prob > thresholds[i]).astype(int)):.3f}  |")
        print("|-------------------|-----------|----------|-----------|---------|")