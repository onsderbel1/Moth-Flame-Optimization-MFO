import numpy as np

def mfo(objective_function, dim, bounds, n_moths=30, max_iter=100, seed=42):
    np.random.seed(seed)

    lb, ub = bounds
    moths = np.random.uniform(lb, ub, (n_moths, dim))
    fitness = np.array([objective_function(m) for m in moths])

    convergence = []

    for iteration in range(max_iter):
        # Sort moths by fitness
        idx = np.argsort(fitness)
        moths = moths[idx]
        fitness = fitness[idx]

        flames = moths.copy()
        flame_no = round(n_moths - iteration * ((n_moths - 1) / max_iter))

        for i in range(n_moths):
            for j in range(dim):
                distance = abs(flames[i % flame_no, j] - moths[i, j])
                t = np.random.uniform(-1, 1)
                moths[i, j] = (
                    distance * np.exp(t) * np.cos(2 * np.pi * t)
                    + flames[i % flame_no, j]
                )

        moths = np.clip(moths, lb, ub)
        fitness = np.array([objective_function(m) for m in moths])

        convergence.append(fitness[0])

    return moths[0], convergence
