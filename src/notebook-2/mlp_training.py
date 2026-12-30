def train_mlp(
        neurons,
        max_epochs,
        n_samples,
        batch_size,
        monitor,
        patience,
        min_delta,
        activation='relu'
    ):

    mlp = MLPClassifier(                # default params:
        hidden_layer_sizes=(neurons,),      # (100,)
        activation=activation,              # 'relu'
        alpha=0.01,                         # 0.0001
        learning_rate_init=0.005,           # 0.001
        random_state=2
    )
    classes = np.unique(y_train)
    rng = np.random.default_rng(42)

    metrics = {
        'train_accuracies': [], 'val_accuracies': [],
        'train_roc_auc': [], 'val_roc_auc': [],
        'train_losses': [], 'val_losses': [],
        'train_pAUC': [], 'val_pAUC': []
    }

    best_loss = float('inf')
    best_pAUC = -float('inf')
    best_model = None
    stopping_epoch = 0
    patience_counter = 0
    stopping = ["Log Loss", "Partial ROC AUC"]

    print(f"MLP Training: {neurons} neurons, {activation} activation function, {stopping[monitor]} early-stopping\n")
    
    for epoch in range(max_epochs):
        indices = rng.permutation(n_samples)
        
        for start_idx in range(0, n_samples, batch_size):       # iterate though batches to ensure
            end_idx = min(start_idx + batch_size, n_samples)    # a full pass of training data
            batch = indices[start_idx:end_idx]

            mlp.partial_fit(
                X_train.drop(columns='sex').iloc[batch],
                y_train.iloc[batch],
                classes=classes
            )
        train_acc = 100*accuracy_score(y_train, mlp.predict(X_train.drop(columns='sex')))
        val_acc = 100*accuracy_score(y_val, mlp.predict(X_val.drop(columns='sex')))
        
        train_probs = mlp.predict_proba(X_train.drop(columns='sex'))[:, 1]
        val_probs = mlp.predict_proba(X_val.drop(columns='sex'))[:, 1]
        
        train_auc = roc_auc_score(y_train, train_probs)
        val_auc = roc_auc_score(y_val, val_probs)

        train_loss = log_loss(y_train, train_probs)
        current_loss = log_loss(y_val, val_probs)

        train_pAUC = roc_auc_score(y_train, train_probs, max_fpr=0.1)
        current_pAUC = roc_auc_score(y_val, val_probs, max_fpr=0.1)

        metrics['train_accuracies'].append(train_acc)
        metrics['val_accuracies'].append(val_acc)
        metrics['train_roc_auc'].append(train_auc)
        metrics['val_roc_auc'].append(val_auc)
        metrics['train_losses'].append(train_loss)
        metrics['val_losses'].append(current_loss)
        metrics['train_pAUC'].append(train_pAUC)
        metrics['val_pAUC'].append(current_pAUC)

        if monitor == 0:
            if current_loss < best_loss - min_delta:    # ensures that the loss is improving (decreasing)
                best_loss = current_loss                # gradually by at least `min_delta` from the
                stopping_epoch = epoch                  # previously recorded best loss
                best_model = copy.deepcopy(mlp)
                patience_counter = 0
            else:
                patience_counter += 1
        elif monitor == 1:
            if current_pAUC > best_pAUC + min_delta:
                best_pAUC = current_pAUC
                stopping_epoch = epoch
                best_model = copy.deepcopy(mlp)
                patience_counter = 0
            else:
                patience_counter += 1

        if epoch % 20 == 0:
            print(f"Epoch {epoch:3d}:  Train AUC: {train_auc:.4f}  |  Val AUC: {val_auc:.4f}  |  Val Log Loss: {current_loss:.4f}  |  Val pAUC: {current_pAUC:.4f}")
        
        if patience_counter >= patience:
            print(f"\nEarly-stopping triggered at epoch {epoch}. Best epoch: {stopping_epoch}, Converged Metrics:")
            print(f"\nEpoch {stopping_epoch:3d}:  Train AUC: {metrics['train_roc_auc'][stopping_epoch]:.4f}   |  Val Log Loss: {metrics['val_losses'][stopping_epoch]:.4f}  |  Val pAUC: {metrics['val_pAUC'][stopping_epoch]:.4f}")
            break
        
    best_val_probs = best_model.predict_proba(X_val.drop(columns='sex'))[:, 1]
    print(f"Converged Validation AUC: {roc_auc_score(y_val, best_val_probs):.4f}")
    
    return metrics, best_val_probs, stopping_epoch, best_model