################---------------  Broadcasting  --------------###############
#  Broadcasting = how NumPy does math between arrays of DIFFERENT shapes.
#  The two rules (compare shapes RIGHT to LEFT, dimension by dimension):
#    1. If one array has fewer dimensions, pad its shape with 1s on the LEFT.
#    2. Two dimensions are compatible when they are EQUAL, or ONE OF THEM IS 1
#       (the 1 stretches to match). Anything else -> ValueError.

import numpy as np

#############------------  Scalar broadcasting  ------------------##############
#  A single number is stretched over every element — the simplest case.

# a = np.array([1, 2, 3])
# print(a * 10)      # [10 20 30]
# print(a + 100)     # [101 102 103]



#############------------  1D row broadcast over a 2D array  ------------------##############
#  shape (2, 3) + shape (3,)  ->  (3,) becomes (1, 3), then stretches to (2, 3)

# a = np.array([[1, 2, 3],
#               [4, 5, 6]])          # shape (2, 3)
# row = np.array([10, 20, 30])       # shape (3,)

# print(a + row)
# # [[11 22 33]
# #  [14 25 36]]



#############------------  Column broadcast (shape (2, 1))  ------------------##############
#  A column vector stretches ACROSS the columns.

# a = np.array([[1, 2, 3],
#               [4, 5, 6]])          # shape (2, 3)
# col = np.array([[100],
#                 [200]])            # shape (2, 1)

# print(a + col)
# # [[101 102 103]
# #  [204 205 206]]



#############------------  Both sides stretch  ------------------##############
#  (3, 1) + (1, 4) -> both 1s stretch -> result (3, 4)

# col = np.array([[0], [10], [20]])      # shape (3, 1)
# row = np.array([1, 2, 3, 4])           # shape (4,) -> (1, 4)

# print(col + row)
# # [[ 1  2  3  4]
# #  [11 12 13 14]
# #  [21 22 23 24]]



#############------------  The classic ValueError  ------------------##############
#  (2, 3) + (2,)  ->  right-to-left: 3 vs 2 — unequal and neither is 1.

# a = np.array([[1, 2, 3],
#               [4, 5, 6]])          # shape (2, 3)
# b = np.array([10, 20])             # shape (2,)

# print(a + b)
# # ValueError: operands could not be broadcast together with shapes (2,3) (2,)

# # Fix: make b a COLUMN so it lines up with axis 0
# print(a + b.reshape(2, 1))
# # [[11 12 13]
# #  [24 25 26]]



#############------------  Real use case: normalize columns  ------------------##############
#  Standardize every feature (column) of a dataset: (X - mean) / std.
#  X is (3, 2), the mean/std along axis=0 are (2,) — broadcasting does the rest.

# X = np.array([[1.0, 10.0],
#               [2.0, 20.0],
#               [3.0, 30.0]])            # shape (3, 2)

# print(X.mean(axis=0))                  # [ 2. 20.]   — one mean per column
# print(X.std(axis=0))                   # [0.81649658 8.16496581]

# X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
# print(X_norm)
# # [[-1.22474487 -1.22474487]
# #  [ 0.          0.        ]
# #  [ 1.22474487  1.22474487]]



#############------------  Real use case: add a bias vector  ------------------##############
#  In ML, outputs of a layer (batch, features) + bias (features,) — pure broadcasting.

# outputs = np.array([[0.5, 1.5, 2.5],
#                     [1.0, 2.0, 3.0]])  # shape (2, 3) — 2 samples, 3 features
# bias = np.array([0.1, 0.2, 0.3])       # shape (3,)

# print(outputs + bias)
# # [[0.6 1.7 2.8]
# #  [1.1 2.2 3.3]]
