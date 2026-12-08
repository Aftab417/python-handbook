import numpy as np

##########################-------  Mathimatical Operations in Numpy  ---------##########################

##################----  Element-wise operations  -----#################### 
#  In NumPy, operations happen element by element.

# a = np.array([1, 2, 3])
# b = np.array([10, 20, 30])

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)



##################----  Operations with a single number  -----#################### 
#  This is extremely useful.

# a = np.array([1, 2, 3])
 
# print(a + 2)
# print(a - 5)
# print(a * 3)
# print(a / 2)



##################----  Comparison operations  -----#################### 
#  gives True/False array

# a = np.array([5, 10, 15, 20])
# print(a > 10)



##################----  Boolean masking   -----#################### 
#  Use for filtering

# a = np.array([5, 10, 15, 20])
# print(a[a > 10])



##################----  Mathematical functions (Built-in)  -----#################### 
# # NumPy has many fast math functions:

# a = np.array([1, 4, 9, 16])

# print(np.sqrt(a))      # square root
# print(np.log(a))       # natural log
# print(np.exp(a))       # e^x





##################----  Aggregation Functions  -----#################### 
# # Aggregation means: reducing an array into one value
# #   like sum, mean, min, max

# a = np.array([1, 2, 3, 4])

# print(np.sum(a))
# print(np.mean(a))
# print(np.min(a))
# print(np.max(a))
# print(np.std(a))
# print(np.var(a))
# print(np.median(a))
 