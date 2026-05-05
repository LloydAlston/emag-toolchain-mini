import numpy as np
from core.simulation import run_simulation

def objective(I, R):
    z, B = run_simulation(I, R)
    return np.max(B)

def grid_search():
    best_score = -np.inf
    best_params = None

    currents = np.linspace(5, 20, 5)
    radii = np.linspace(0.05, 0.2, 5)

    for I in currents:
        for R in radii:
            score = objective(I, R)

            if score > best_score:
                best_score = score
                best_params = (I, R)

    return best_params, best_score