################---------------  Joining and Splitting Arrays  --------------###############
#  Joining  = combining multiple arrays into one (concatenate, vstack, hstack, stack)
#  Splitting = cutting one array into multiple pieces (split, array_split, vsplit, hsplit)

import numpy as np

#############------------  concatenate (1D)  ------------------##############
#  Glues arrays end to end along an EXISTING axis.

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# print(np.concatenate([a, b]))        # [1 2 3 4 5 6]
# print(np.concatenate([a, b, a]))     # [1 2 3 4 5 6 1 2 3]



#############------------  concatenate (2D) with axis  ------------------##############
#  axis=0 -> stack on top of each other (more rows)
#  axis=1 -> glue side by side (more columns)

# m1 = np.array([[1, 2],
#                [3, 4]])
# m2 = np.array([[5, 6],
#                [7, 8]])

# print(np.concatenate([m1, m2], axis=0))
# # [[1 2]
# #  [3 4]
# #  [5 6]
# #  [7 8]]

# print(np.concatenate([m1, m2], axis=1))
# # [[1 2 5 6]
# #  [3 4 7 8]]



#############------------  vstack / hstack / dstack  ------------------##############
#  Shortcuts with a clear direction built in:
#    vstack -> vertical   (rows,    like axis=0)
#    hstack -> horizontal (columns, like axis=1)
#    dstack -> depth      (a 3rd axis)

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# print(np.vstack([a, b]))
# # [[1 2 3]
# #  [4 5 6]]

# print(np.hstack([a, b]))       # [1 2 3 4 5 6]

# print(np.dstack([a, b]))       # shape (1, 3, 2) — pairs elements in depth
# # [[[1 4]
# #   [2 5]
# #   [3 6]]]



#############------------  stack (creates a NEW axis)  ------------------##############
#  concatenate joins along an existing axis; stack ADDS one.
#  Two (3,) arrays -> stack gives shape (2, 3).

# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# s = np.stack([a, b])           # default axis=0
# print(s.shape)                 # (2, 3)
# print(s)
# # [[1 2 3]
# #  [4 5 6]]

# print(np.stack([a, b], axis=1))    # shape (3, 2) — pair up element-wise
# # [[1 4]
# #  [2 5]
# #  [3 6]]



#############------------  split (equal parts only)  ------------------##############
#  np.split raises an error if the array does NOT divide evenly.

# a = np.arange(6)                    # [0 1 2 3 4 5]
# print(np.split(a, 3))               # [array([0, 1]), array([2, 3]), array([4, 5])]

# # np.split(a, 4)                    # ValueError: array split does not result in an equal division



#############------------  array_split (uneven allowed)  ------------------##############
#  Same idea, but extra elements go to the FIRST chunks.

# a = np.arange(7)                    # [0 1 2 3 4 5 6]
# print(np.array_split(a, 3))         # [array([0, 1, 2]), array([3, 4]), array([5, 6])]



#############------------  vsplit / hsplit (2D)  ------------------##############
#  vsplit -> cut into blocks of rows      (needs axis 0 divisible)
#  hsplit -> cut into blocks of columns   (needs axis 1 divisible)

# m = np.arange(16).reshape(4, 4)
# print(m)
# # [[ 0  1  2  3]
# #  [ 4  5  6  7]
# #  [ 8  9 10 11]
# #  [12 13 14 15]]

# top, bottom = np.vsplit(m, 2)
# print(top)
# # [[0 1 2 3]
# #  [4 5 6 7]]

# left, right = np.hsplit(m, 2)
# print(left)
# # [[ 0  1]
# #  [ 4  5]
# #  [ 8  9]
# #  [12 13]]
