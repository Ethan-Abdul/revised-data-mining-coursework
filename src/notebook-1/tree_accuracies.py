def model_accuracy(data, stage, gb=None):
    predictions = []
    accuracies = []

    print("    ---- TREE RESULTS ----")

    if gb is None:
        trees = [dt_model, rf_model]
    else:
        trees = [dt_model, rf_model, gb_model]

    for i in range(len(trees)):
        print(f"\n  -- {names[i]} Results --")

        pred = trees[i].predict(data[0])
        acc = round(100*accuracy_score(pred, data[1]), 1)
        print(f" {stage} Accuracy:\t{acc}%")

        predictions.append(pred)
        accuracies.append(acc)
        
    return predictions, accuracies