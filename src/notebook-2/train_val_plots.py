def plot_metrics(metrics, stop_epoch, title):
    labels = []
    # training and validation metrics
    labels.append(str(round(metrics['train_accuracies'][stop_epoch], 2)) + "%")
    labels.append(str(round(metrics['val_accuracies'][stop_epoch], 2)) + "%")

    labels.append(str(round(metrics['train_roc_auc'][stop_epoch], 4)))
    labels.append(str(round(metrics['val_roc_auc'][stop_epoch], 4)))

    labels.append(str(round(metrics['train_losses'][stop_epoch], 4)))
    labels.append(str(round(metrics['val_losses'][stop_epoch], 4)))
    
    # metric curves plotting
    metric, curve = [], ["Accuracy", "ROC AUC", "Loss"]
    for name in metrics:
        metric.append(name)

    _, ax = plt.subplots(1, 3, figsize=(18, 5))

    for i in range(3):
        ax[i].plot(
            metrics[metric[2*i]],
            label=f'Converged Training {curve[i]}: ' + labels[2*i])
        
        ax[i].plot(
            metrics[metric[2*i  +1]],
            label=f'Converged Validation {curve[i]}: ' + labels[2*i + 1])

        ax[i].axvline(
            stop_epoch, c='black',
            linestyle='--',
            linewidth=1.2,
            alpha=0.5,
            label='Converged at Epoch: ' + str(stop_epoch))

        ax[i].set_title(title + f' Training & Validation {curve[i]} Curves')
        ax[i].set_xlabel('Epochs')
        ax[i].grid(alpha=0.5)
        ax[i].legend()

    plt.tight_layout()
    plt.show()