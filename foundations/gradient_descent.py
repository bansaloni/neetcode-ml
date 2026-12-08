import random
class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        
        def f(x):
            return x**2

        def f_dash(x):
            return 2*x

        x = init
        for i in range(iterations):
            x = x - learning_rate*f_dash(x)
        return round(x, 5)
