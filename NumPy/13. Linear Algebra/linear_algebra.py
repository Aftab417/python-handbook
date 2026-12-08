################---------------  Linear Algebra Essentials  --------------###############
#  Matrix multiplication: @ (or np.matmul / np.dot)  —  NOT the element-wise *
#  np.linalg toolbox: inv, det, solve, eig, norm
#  This is the math engine behind ML: predictions, neural layers, distances.

import numpy as np

#############------------  Dot product (1D)  ------------------##############
#  Multiply element-wise, then sum: 1*4 + 2*5 + 3*6

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# print(np.dot(a, b))      # 32
# print(a @ b)             # 32   — same thing, modern syntax



#############------------  Matrix multiplication: @ / matmul  ------------------##############
#  Rows of A times columns of B. Shapes must chain: (2,2) @ (2,2) -> (2,2)

# A = np.array([[1, 2],
#               [3, 4]])
# B = np.array([[5, 6],
#               [7, 8]])

# print(A @ B)             # matrix product
# # [[19 22]
# #  [43 50]]

# print(A * B)             # element-wise — a DIFFERENT operation!
# # [[ 5 12]
# #  [21 32]]

# # matrix @ vector: (2,2) @ (2,) -> (2,)
# v = np.array([1, 1])
# print(A @ v)             # [3 7]



#############------------  Transpose recap  ------------------##############
#  Rows become columns. Often needed to make shapes chain for @.

# A = np.array([[1, 2],
#               [3, 4]])
# print(A.T)
# # [[1 3]
# #  [2 4]]



#############------------  Determinant and inverse  ------------------##############
#  det(A) != 0  ->  A is invertible;  inv(A) @ A = identity

# A = np.array([[2, 1],
#               [1, 3]])

# print(np.linalg.det(A))          # 5.000000000000001 — tiny float error is normal
# print(np.linalg.inv(A))
# # [[ 0.6 -0.2]
# #  [-0.2  0.4]]

# print(np.linalg.inv(A) @ A)      # identity (with float rounding)
# # [[1. 0.]
# #  [0. 1.]]



#############------------  Solving a linear system  ------------------##############
#  Worked example — two equations, two unknowns:
#       2x + 1y = 5
#       1x + 3y = 10
#  In matrix form: A @ [x, y] = b

# A = np.array([[2, 1],
#               [1, 3]])
# b = np.array([5, 10])

# solution = np.linalg.solve(A, b)
# print(solution)                  # [1. 3.]   ->  x = 1, y = 3

# # check: plug it back in
# print(A @ solution)              # [ 5. 10.] — matches b

# # solve() is faster and more accurate than inv(A) @ b — prefer it always



#############------------  Eigenvalues and eigenvectors  ------------------##############
#  A @ v = lambda * v : directions the matrix only stretches, never rotates.
#  (Foundation of PCA — principal components ARE eigenvectors.)

# A = np.array([[2, 0],
#               [0, 3]])

# values, vectors = np.linalg.eig(A)
# print(values)        # [2. 3.]
# print(vectors)       # each COLUMN is one eigenvector
# # [[1. 0.]
# #  [0. 1.]]



#############------------  Norm (length of a vector)  ------------------##############
#  Euclidean length: sqrt(3^2 + 4^2) = 5. Distances in ML are norms.

# v = np.array([3, 4])
# print(np.linalg.norm(v))             # 5.0

# p1 = np.array([0, 0])
# p2 = np.array([6, 8])
# print(np.linalg.norm(p2 - p1))       # 10.0 — distance between two points
