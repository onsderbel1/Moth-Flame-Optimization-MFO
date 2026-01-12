from mfo import mfo
from benchmarks import sphere, rastrigin
import matplotlib.pyplot as plt

DIM = 10
BOUNDS = (-5.12, 5.12)

best_sol, conv = mfo(
    objective_function=rastrigin,
    dim=DIM,
    bounds=BOUNDS,
    n_moths=30,
    max_iter=200
)

print("Best solution:", best_sol)
print("Best fitness:", conv[-1])

plt.plot(conv)
plt.title("MFO Convergence Curve")
plt.xlabel("Iterations")
plt.ylabel("Fitness")
plt.grid()
plt.show()
