import numpy as np
from system import LinearSystem
from lqr import lqr
from plot import plot_results

def main():
    # System matrices
    A = np.array([[1.1, 0.1],
                  [0.0, 1.0]])
    
    B = np.array([[0.0],
                  [1.0]])

    # Cost matrices
    Q = np.eye(2)
    R = np.array([[0.1]])

    # Initial state
    x0 = np.array([2.0, 0.0])

    # Build system
    system = LinearSystem(A, B, x0)

    # Compute LQR gain
    K = lqr(A, B, Q, R)

    # Simulation
    N = 50
    states = []
    controls = []

    for _ in range(N):
        x = system.x
        u = -K @ x

        states.append(x.copy())
        controls.append(u.copy())

        system.step(u)

    plot_results(states, controls)

if __name__ == "__main__":
    main()