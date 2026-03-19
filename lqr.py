import numpy as np
from scipy.linalg import solve_discrete_are

def lqr(A, B, Q, R):
    """
    Solve discrete-time LQR
    """
    P = solve_discrete_are(A, B, Q, R)
    K = np.linalg.inv(B.T @ P @ B + R) @ (B.T @ P @ A)
    return K