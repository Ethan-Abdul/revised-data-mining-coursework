names = ["Decision Tree", "Random Forest", "GBoosted Tree"]

def model_comparison(acc1, acc2, stage):
    print("    ---- TREE RESULTS ----")

    for i in range(len(acc1)):
        print(f"\n  -- {names[i]} Results --")
        print(f" {stage[0]} Accuracy:\t{acc1[i]}%")
        print(f" {stage[1]} Accuracy:\t{acc2[i]}%")
        print(f" Overall Accuracy:\t{round((acc2[i] + acc1[i])/2, 1)}%")
        print(f" Net Difference:{round(acc2[i] - acc1[i], 2):>12}%")