import numpy as np


#######################----------------- Adding Elements in Array  ------------------###################### 
# These are two methods for adding new element in numpy array:

#################------------- np.append()  -------------################ 
# #  Add element at the end of array. Create new arry. don't change the origional:

# a = np.array([1, 2, 3])
# a2 = np.append(a, 99)

# print(a2)
 


#################------------ np.insert() -------------################ 
# #  Add element at specific index.  

# a = np.array([10, 20, 30, 40])

# b = np.insert(a, 2, 999)

# print(b)


########------- Insert in 2D --------########### 
## Inserting in 2D axis matters

# arr = np.array([[1, 2],
#                 [3, 4]])

# # Insert a row (axis=0):
# print(np.insert(arr, 1, [9, 9], axis=0))

# # Insert a column (axis=1):
# print(np.insert(arr, 1, [7, 7], axis=1))
   










#######################----------------- Removing Elements from Array  ------------------################ 
# # np.delete():  Remove element by index:

# a = np.array([10, 20, 30, 40])

# b = np.delete(a, 1)
# print(b)



############----------- Delete From 2D  -------------############# 
# # Deleting from 2D axis matters

# arr = np.array([[1, 2, 3],
#                 [4, 5, 6]])


# # Delete a row:
# print(np.delete(arr, 1, axis=0))


# # Delete a column:
# print(np.delete(arr, 1, axis=1))
   










########################------------------- Splitting Arrays  -------------------######################## 


# ####### np.split(): split array into equal parts
# a = np.array([1, 2, 3, 4, 5, 6])

# parts = np.split(a, 3)
# print(parts)



# ####### np.array_split(): works even if not equal
# a = np.array([1, 2, 3, 4, 5])

# parts = np.array_split(a, 3)
# print(parts)





#############---------- Split 2D arrays  -----------############## 
# arr = np.array([[1, 2, 3, 4],
#                 [5, 6, 7, 8]])


# # Split into 2 parts row-wise:
# parts = np.vsplit(arr, 2)
# print(parts[0])
# print(parts[1])


# # Split into 2 parts column-wise:
# parts = np.hsplit(arr, 2)
# print(parts[0])
# print(parts[1])









########################------------------- Concatenating Arrays  -------------------######################## 
# #  Join arrays end-to-end
 
# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# c = np.concatenate([a, b])
# print(c)



###########--------- Concatenating 2D Arrays  ---------############ 
# # axis is important

# A = np.array([[1, 2],
#               [3, 4]])

# B = np.array([[5, 6],
#               [7, 8]])



# #  axis=0 → row-wise (vertical)
# print(np.concatenate([A, B], axis=0))


# # axis=1 → column-wise (horizontal)
# print(np.concatenate([A, B], axis=1))
