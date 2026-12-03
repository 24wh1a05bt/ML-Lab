from scipy.optimize import minimize

result = minimize(lambda x: (x[0] - 3)**2, [0])

print("Minimum value:", result.fun)
print("Value of x:", result.x[0])