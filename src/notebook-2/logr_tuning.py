penalties = ['l1', 'l2']
C = np.logspace(-2, 2, 5)

accuracies = []
roc_auc = []

print(" -  LOGISTIC REGRESSION: HYPERPARAMETER TUNING & VALIDATION  -\n")
print("|=============================================================|")
print("|        Logistic Regression Models: Liblinear Solver         |")
print("|==============================|==============================|")
print("|  L1 (Lasso) Regularisation   |  L2 (Ridge) Regularisation   |")
print("|------------------------------|------------------------------|")

for c in C:
    for penalty in penalties:
        logr = LogisticRegression(
            solver='liblinear',
            penalty=penalty,
            C=c, random_state=1)

        logr.fit(X_train, y_train)
        logr_val = logr.predict(X_val)
        logr_prob = logr.predict_proba(X_val)[:,1]

        accuracies.append(100*accuracy_score(y_val, logr_val))
        roc_auc.append(roc_auc_score(y_val, logr_prob))

    print(f"|    Inverse Reg: c: {
        c:>5}     |    Inverse Reg: c: {
            c:>5}     |\n|  Accuracy: {
                accuracies[-2]:.1f}%, AUC: {
                    roc_auc[-2]:.3f} |  Accuracy: {
                        accuracies[-1]:.1f}%, AUC: {
                            roc_auc[-1]:.3f} |")
    print("|- - - - - - - - - - - - - - - | - - - - - - - - - - - - - - -|")