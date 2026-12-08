import numpy as np


############----  Indexing in 1D Array  ----############

# a = np.array([10, 20, 30, 40, 50])
# print(a[0])   # 10
# print(a[2])   # 30

# print(a[-1])  # 50
# print(a[-2])  # 40



############----  Slicing in 1D Array  ----############
# a = np.array([10, 20, 30, 40, 50])

# print(a[1:4])     # [20 30 40]
# print(a[:3])      # [10 20 30]
# print(a[2:])      # [30 40 50]
# print(a[::2])     # [10 30 50]
# print(a[::-1])    # [50 40 30 20 10]




############----  Indexing in 2D Arrays  ----############
# arr = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])


# #  Access a full row
# print(arr[0])     # [1 2 3]
# print(arr[2])     # [7 8 9]

# # Access a full column.  Use ':' for columns
# print(arr[:, 0])   # first column -> [1 4 7]
# print(arr[:, 2])   # third column -> [3 6 9]



# #  Access a single element
# print(arr[0, 0])   # 1
# print(arr[1, 2])   # 6
# print(arr[2, 1])   # 8







############----  Slicing in 2D Arrays  ----############

# arr = np.array([
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ])


# # Extract a sub-matrix
# print(arr[0:2, 0:2])


# # Take all rows but some columns
# print(arr[:, 1:3])

# # Take some rows but all columns
# print(arr[1:3, :])








############----  Fancy Indexing  ----############
# # Picking specific indexes

# a = np.array([10, 20, 30, 40, 50])
# print(a[[0, 2, 4]])




############----  Boolean Masking  ----############
# This is used to filter data.

# a = np.array([10, 20, 30, 40, 50])

# mask = a > 25
# print(mask)

# print(a[a > 25])






############----  Quick Cheat Sheet  ----############

# 1D:
# a[i] → element
# a[start:stop:step] → slice


# 2D:
# arr[row, col] → element
# arr[row_slice, col_slice] → sub-matrix
# arr[:, col] → full column
# arr[row, :] → full row