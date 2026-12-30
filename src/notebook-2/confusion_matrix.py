def threshold_confusion_matrix(title, thresholds, threshold_values, classifications, subset):
    print(title)
    print("- Confusion Matrices -")
    for i in thresholds:
        print(f"Threshold: {threshold_values[i]:.3f}\n{confusion_matrix(subset, classifications[i])[::-1, ::-1]}")
        print("----------------------")