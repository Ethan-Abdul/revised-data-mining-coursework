# l1
logr_l1 = LogisticRegression(solver='liblinear', penalty='l1', C=0.1, random_state=1)
logr_l1.fit(X_train, y_train)

logr_l1_2 = LogisticRegression(solver='liblinear', penalty='l1', C=1.0, random_state=1)
logr_l1_2.fit(X_train, y_train)

# l2
logr_l2 = LogisticRegression(solver='liblinear', penalty='l2', C=0.1, random_state=1)
logr_l2.fit(X_train, y_train)

logr_l2_2 = LogisticRegression(solver='liblinear', penalty='l2', C=1.0, random_state=1)
logr_l2_2.fit(X_train, y_train)