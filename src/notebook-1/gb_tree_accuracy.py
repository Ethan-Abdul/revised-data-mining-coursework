names = ["Decision Tree", "Random Forest", "GBoosted Tree"]

def gb_accuracy(pred, stage):
    print(f"\n  -- {names[-1]} Results --")
    
    if stage == "Training":
        acc = round(accuracy_score(pred, y_train), 2)
    elif stage == "Validation":
        acc = round(accuracy_score(pred, y_val), 2)
    else:
        acc = round(accuracy_score(pred, y_test), 2)

    print(f" {stage} Accuracy:\t{100*acc}%")
    return 100*acc