import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
new_col = np.array([10, 20, 30])

temp = np.delete(arr, 1, axis=1)
updated_arr = np.insert(temp, 1, new_col, axis=1)

print("Original Array:\n", arr)
print("Updated Array:\n", updated_arr)
