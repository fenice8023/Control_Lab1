import numpy as np

class LinearSystem:
    def __init__(self, A, B, x0):
        self.A = A
        self.B = B
        self.x = x0

    def step(self, u):
        self.x = self.A @ self.x + self.B @ u
        return self.x