################---------------  Sorting and Searching  --------------###############
#  Sorting:   np.sort (returns a sorted COPY)  vs  arr.sort() (in-place)
#  Searching: where, argmax/argmin, argsort, searchsorted, unique, any/all

import numpy as np

#############------------  np.sort vs arr.sort()  ------------------##############
#  np.sort(a)  -> returns a NEW sorted array, original untouched
#  a.sort()    -> sorts IN PLACE, returns None

# a = np.array([30, 10, 50, 20, 40])

# print(np.sort(a))    # [10 20 30 40 50]
# print(a)             # [30 10 50 20 40]   — original unchanged

# a.sort()             # in-place — careful: returns None!
# print(a)             # [10 20 30 40 50]



#############------------  Sorting 2D arrays with axis  ------------------##############
#  axis=1 (default) -> sort inside each ROW
#  axis=0           -> sort down each COLUMN

# m = np.array([[3, 1, 2],
#               [9, 7, 8]])

# print(np.sort(m))            # same as axis=1 — each row sorted
# # [[1 2 3]
# #  [7 8 9]]

# m2 = np.array([[9, 1],
#                [3, 7]])
# print(np.sort(m2, axis=0))   # each column sorted independently
# # [[3 1]
# #  [9 7]]



#############------------  argsort (indexes that WOULD sort)  ------------------##############
#  Returns the order of indexes — key for sorting one array by another.

# a = np.array([30, 10, 20])
# order = np.argsort(a)
# print(order)             # [1 2 0]   — a[1]=10 first, then a[2]=20, then a[0]=30
# print(a[order])          # [10 20 30]

# # sort names by their scores:
# names = np.array(["ali", "sara", "omar"])
# scores = np.array([70, 95, 85])
# print(names[np.argsort(scores)[::-1]])    # ['sara' 'omar' 'ali'] — highest first



#############------------  np.where  ------------------##############
#  Form 1: np.where(condition)          -> indexes where condition is True
#  Form 2: np.where(condition, x, y)    -> element-wise if/else

# a = np.array([5, 10, 15, 20])

# print(np.where(a > 10))              # (array([2, 3]),) — a tuple of index arrays
# print(np.where(a > 10, 1, 0))        # [0 0 1 1]
# print(np.where(a > 10, a, 0))        # [ 0  0 15 20] — keep value or zero it



#############------------  argmax / argmin  ------------------##############
#  INDEX of the max/min (np.max gives the value, np.argmax gives the position).

# a = np.array([5, 30, 15, 20])

# print(np.argmax(a))      # 1   — the 30 sits at index 1
# print(np.argmin(a))      # 0
# print(a[np.argmax(a)])   # 30



#############------------  searchsorted  ------------------##############
#  For a SORTED array: index where a value would be inserted to keep order.

# a = np.array([1, 3, 5, 7])

# print(np.searchsorted(a, 4))             # 2   — 4 goes between 3 and 5
# print(np.searchsorted(a, [0, 5, 8]))     # [0 2 4]



#############------------  unique  ------------------##############
#  Sorted unique values; return_counts=True also counts them.

# a = np.array([3, 1, 2, 3, 1])

# print(np.unique(a))                          # [1 2 3]
# values, counts = np.unique(a, return_counts=True)
# print(values)     # [1 2 3]
# print(counts)     # [2 1 2]



#############------------  any / all  ------------------##############
#  any -> is AT LEAST ONE element True?     all -> are ALL elements True?

# a = np.array([5, 10, 15, 20])

# print(np.any(a > 15))    # True    — 20 passes
# print(np.all(a > 15))    # False   — 5, 10, 15 fail
# print(np.all(a > 0))     # True
