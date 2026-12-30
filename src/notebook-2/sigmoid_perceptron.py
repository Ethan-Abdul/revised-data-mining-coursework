def sigmoid(z):
    return 1/(1 + np.exp(-z))


def compute_cost(w, b):
    sum = 0
    
    for i in range(m):
        z = np.dot(w, X[i]) + b
        g = sigmoid(z)
        sum += - y[i] * np.log(g) - (1 - y[i]) * np.log(1 - g)

    return (1/m) * sum


def compute_gradients(w, b):
    w_partial = np.zeros(n)
    b_partial = 0

    z = np.dot(X, w) + b
    g = sigmoid(z)

    for i in range(m):
        b_partial += (g[i] - y[i])

        for j in range(n):
            w_partial[j] += (g[i] - y[i]) * X[i, j]

    return (1/m) * b_partial, (1/m) * w_partial


def gradient_descent(alpha, iterations):
    w = np.zeros(n)
    b = 0

    for i in range(1, iterations + 1):
        b_p, w_p = compute_gradients(w, b)

        w = w - alpha * w_p
        b = b - alpha * b_p
        
        if i == 1 or i % 100 == 0:
            print(f"Iteration {i}: Cost {compute_cost(w, b):.3f}")
        
    return w, b