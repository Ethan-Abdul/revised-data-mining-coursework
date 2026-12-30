def neuron_eval(epochs, n_samples, batch_size, monitor, patience, min_delta, activation='relu'):
    for neurons in [4, 8, 16, 32, 64]:
        _, _, _, _ = train_mlp(neurons, epochs, n_samples, batch_size, monitor, patience, min_delta, activation)
        print("\n" + "="*100 + "\n")