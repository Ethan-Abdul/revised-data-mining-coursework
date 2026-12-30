print("                          - - - - - - - - -| MODEL EVALUATIONS |- - - - - - - - -")
for i in range(len(train_pred)):
    print(f"\n {i+1}. {names[i]}")
    print("------------------")
    print("  Confusion Matrix   |    ROC-AUC Value    |      F1 Score     |     Accuracy    |     Log Loss    |     Subset")
    print("=====================|=====================|===================|=================|=================|===============")
    print(f"{
        confusion_matrix(np.array(y_train), train_pred[i])[::-1, ::-1]}        |        {
            round(roc_auc_score(np.array(y_train), train_pred[i]), 2)}         |        {
                round(f1_score(np.array(y_train), train_pred[i]), 2)}       |      {
                    train_acc[i]}%      |       {
                        round(log_loss(np.array(y_train), train_pred[i]), 2):<4}      |    Training")
    print("- - - - - - - - - - -|- - - - - - - - - - -|- - - - - - - - - -|- - - - - - - - -|- - - - - - - - -|- - - - - - - -")

    print(f"{
        confusion_matrix(np.array(y_val), val_pred[i])[::-1, ::-1]}          |        {
            round(roc_auc_score(np.array(y_val), val_pred[i]), 2)}         |        {
                round(f1_score(np.array(y_val), val_pred[i]), 2)}       |      {
                    val_acc[i]}%      |       {
                        round(log_loss(np.array(y_val), val_pred[i]), 2)}      |   Validation")
    print("- - - - - - - - - - -|- - - - - - - - - - -|- - - - - - - - - -|- - - - - - - - -|- - - - - - - - -|- - - - - - - -")

    print(f"{
        confusion_matrix(np.array(y_test), test_pred[i])[::-1, ::-1]}          |        {
            round(roc_auc_score(np.array(y_test), test_pred[i]), 2)}         |        {
                round(f1_score(np.array(y_test), test_pred[i]), 2):<4}       |      {
                    test_acc[i]}%      |       {
                        round(log_loss(np.array(y_test), test_pred[i]), 2)}      |    Testing")
    print("- - - - - - - - - - -|- - - - - - - - - - -|- - - - - - - - - -|- - - - - - - - -|- - - - - - - - -|- - - - - - - -")