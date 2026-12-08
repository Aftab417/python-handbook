import numpy as np

#################--------------  reshape()  ---------------####################
# change shape without changing data

# a = np.array([1, 2, 3, 4, 5, 6])
# b = a.reshape(2, 3)

# print(b)
# print(a.reshape(3, 2))



# # Using -1:  “NumPy, automatically calculate this dimension for me”

# a = np.array([1, 2, 3, 4, 5, 6])

# print(a.reshape(2, -1))
# print(a.reshape(-1, 2))







#################--------------  flatten()  ---------------####################
# # convert multi-d array to 1D. So changing flat will NOT change original:

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])

# flat = arr.flatten()
# print(flat)




#################--------------  ravel() ---------------####################
# #  ravel() does almost the same thing as flatten: but it tries to return a view (not copy)

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])

# rav = arr.ravel()
# print(rav)








#################--------------  transpose() ---------------####################
# #  swap rows and columns. Flip the matrix across diagonal.

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])

# t = arr.transpose()
# print(t)
# print(t.shape)

# # Shortcut for transpose: .T
# print(arr.T)
