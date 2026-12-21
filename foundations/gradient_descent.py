class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        xnew = init
        for i in range(0,iterations,1):
            xnew = xnew - (learning_rate*2*xnew)
        return round(xnew,5)
