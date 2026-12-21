import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
elements = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i + 1} elements separated by space: ").split()))
    elements.append(row)

arr = np.array(elements)
sorted_arr = np.sort(arr, axis=0)

print("Original Array:\n", arr)
print("Column-wise Sorted Array:\n", sorted_arr)
