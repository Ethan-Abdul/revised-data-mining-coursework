import random
random.seed(1)

seeds = []
for _ in range(6):
    seeds.append(random.randint(1, 1000))
seeds


train_probabilities = []
val_probabilities = []
test_probabilities = []

gb_importance = 0

for seed in seeds:
    gb_model = GradientBoostingClassifier(
        max_depth=2,
        random_state=seed)
    
    gb_model.fit(X_train, y_train)

    train_probs = gb_model.predict_proba(X_train)
    train_probabilities.append(train_probs)

    val_probs = gb_model.predict_proba(X_val)
    val_probabilities.append(val_probs)

    test_probs = gb_model.predict_proba(X_test)
    test_probabilities.append(test_probs)

    gb_importance += gb_model.feature_importances_

mean_train_probabilities = np.mean(train_probabilities, axis=0)
gb_train_pred = np.argmax(mean_train_probabilities, axis=1)

mean_val_probabilities = np.mean(val_probabilities, axis=0)
gb_val_pred = np.argmax(mean_val_probabilities, axis=1)

mean_test_probabilities = np.mean(test_probabilities, axis=0)
gb_test_pred = np.argmax(mean_test_probabilities, axis=1)