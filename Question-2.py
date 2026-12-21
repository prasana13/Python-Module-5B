import numpy as np

x = np.array([3, 5, 1, 8, 2])
y = np.array([2, 5, 4, 6, 2])

indices = np.where(x >= y)
print("Array x:", x)
print("Array y:", y)
print("Indices where x >= y:", indices[0])
