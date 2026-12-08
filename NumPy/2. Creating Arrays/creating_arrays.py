################---------------  Creating Numpy Array  --------------###############
#  Following are the important methods for creating numpy array

import numpy as np

#############------------  From List & tuple  ------------------##############
# # from list:
# arr = np.array([1, 2, 3, 4, 5]) 
# print(arr)


# # from tuple:
# arr2 = np.array((1, 2, 3, 4, 5))
# print(arr2)


# # in 2D:
# arr_2d = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
# print(arr_2d)



# ###########--------------  Array of zeros  ---------------#############
# arr = np.zeros(5)
# print(arr)


# arr = np.zeros((2, 3))
# print(arr)


# # ###########--------------  Array of ones  ---------------#############
# arr = np.ones(4)
# print(arr)


# arr = np.ones((3, 2))
# print(arr)



# ###########--------------  Array of specific value  ---------------#############
# arr = np.full(3, 5)
# print(arr)


# arr = np.full((3, 3), 5)
# print(arr)



# ###########--------------  Array with range   ---------------#############
# arr = np.arange(2, 10)
# print(arr)


# arr = np.arange(1, 9, 2)
# print(arr)




# ###########--------------  Array with evenly spacing  ---------------#############
# arr = np.linspace(0, 10, 5)
# print(arr)





# ###########--------------  Array of identity matrix  ---------------#############
# arr = np.eye(5)
# print(arr)