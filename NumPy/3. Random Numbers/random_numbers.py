################----------- random module ---------##################
# np.random is a module inside NumPy that generates random numbers.


import numpy as np


# ###################------------  np.random.rand() --------------###############
# #  Generates random float numbers between 0 and 1.  

# #  1D:
# arr = np.random.rand(3)
# print(arr)


# #  2D:
# arr = np.random.rand(2, 3)
# print(arr)





#####################------------  np.random.randint() --------------###############
# #  Generates random integers in a given range.

# arr = np.random.randint(1, 10, size=(5)) 
# print(arr) 

# arr = np.random.randint(1, 20, size=(2, 3))
# print(arr)


# #  give a random number between start and end number
# arr = np.random.randint(1, 10) 
# print(arr) 





####################-------------  np.random.randn()  -------------#################
# Generates random numbers from a normal distribution (Gaussian distribution).

# arr = np.random.randn(5)
# print(arr)


# arr2d = np.random.randn(2, 3)
# print(arr2d)





####################-------------  np.random.uniform()  -------------#################
# # Generate random floats between low and high

# arr = np.random.uniform(10, 20, size=5)
# print(arr)




####################-------------  np.random.seed()  -------------#################
# By default, random numbers change every time.
# But in ML, you often want same results every time (for reproducibility).


# np.random.seed(42)
# print(np.random.rand(5))





####################-------------  Real Example (How ML uses random arrays)  -------------#################

# #  Example: random dataset (features)
# X = np.random.rand(100, 3)   # 100 samples, 3 features
# print(X)




# #  Example: random weights
# weights = np.random.randn(3)
# print(weights)
