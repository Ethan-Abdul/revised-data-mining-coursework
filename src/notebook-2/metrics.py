def model_evaluation(title, thresholds, model_probs, subset, fpr, tpr):
    
    classifications = []

    for threshold in thresholds:
        labels = (model_probs >= threshold).astype(int)
        classifications.append(labels)
    
    if len(fpr) == 0: # the fpr and tpr are calculated if not provided
        for i, labels in enumerate(classifications):
            confusion = confusion_matrix(subset, classifications[i])[::-1, ::-1]
            fpr.append(confusion[1][0] / (confusion[1][0] + confusion[1][1]))
            tpr.append(confusion[0][0] / (confusion[0][0] + confusion[0][1]))

    print("|=======================================================================================|")
    print(title)
    print("|===========|=============|============|===========|===========|=============|==========|")
    print("| Threshold |    Value    |  Accuracy  |    FPR    |    TPR    |   F1 Score  |   Loss   |")
    print("|===========|=============|============|===========|===========|=============|==========|")

    for i, labels in enumerate(classifications):
        acc = 100 * accuracy_score(subset, labels)
        f1 = f1_score(subset, labels)
        loss = log_loss(subset, labels)
        print(f"|     {
            i:<2}    |    {
                thresholds[i]:5.3f}    |  {
                    acc:6.2f}%   |   {
                            fpr[i]:.3f}   |   {
                                tpr[i]:.3f}   |    {
                                    f1:.3f}    |  {
                                        loss:6.3f}  |")
        print("|-----------|-------------|------------|-----------|-----------|-------------|----------|")

    return classifications