################---------------  Saving and Loading Arrays  --------------###############
#  Binary (fast, exact):  np.save / np.load (.npy),  np.savez (.npz — several arrays)
#  Text  (human-readable): np.savetxt / np.loadtxt,  np.genfromtxt (handles missing data)
#  NOTE: these examples create small files in the current folder when uncommented.

import numpy as np

#############------------  save / load a single array (.npy)  ------------------##############
#  .npy keeps the exact dtype and shape — the best default for NumPy-to-NumPy.

# a = np.array([[1, 2, 3],
#               [4, 5, 6]])

# np.save("my_array.npy", a)          # extension .npy is added automatically if missing
# loaded = np.load("my_array.npy")
# print(loaded)
# # [[1 2 3]
# #  [4 5 6]]
# print(loaded.dtype)                 # int64 — dtype survives the round trip



#############------------  savez: several arrays in ONE file (.npz)  ------------------##############
#  Saved by keyword name; load gives a dict-like object.

# x = np.array([1, 2, 3])
# y = np.array([[1.5, 2.5],
#               [3.5, 4.5]])

# np.savez("bundle.npz", features=x, weights=y)

# data = np.load("bundle.npz")
# print(data.files)             # ['features', 'weights']
# print(data["features"])       # [1 2 3]
# print(data["weights"])
# # [[1.5 2.5]
# #  [3.5 4.5]]

# # np.savez_compressed(...) — same API, smaller files for large arrays



#############------------  savetxt / loadtxt (CSV-style text)  ------------------##############
#  Human-readable, opens in Excel — but text only supports 1D/2D numeric data.

# m = np.array([[1, 2, 3],
#               [4, 5, 6]])

# np.savetxt("data.csv", m, delimiter=",", fmt="%d")     # fmt="%d" -> plain integers
# # file contents:
# # 1,2,3
# # 4,5,6

# back = np.loadtxt("data.csv", delimiter=",")
# print(back)                    # loadtxt always gives floats by default
# # [[1. 2. 3.]
# #  [4. 5. 6.]]

# # skip a header line when reading someone else's CSV:
# # np.loadtxt("data.csv", delimiter=",", skiprows=1)



#############------------  genfromtxt: text with MISSING values  ------------------##############
#  loadtxt CRASHES on empty fields. genfromtxt turns them into nan
#  (or any value you choose with filling_values).

# # build a messy file first:
# with open("messy.csv", "w") as f:
#     f.write("1,2,3\n4,,6\n7,8,\n")

# data = np.genfromtxt("messy.csv", delimiter=",")
# print(data)
# # [[ 1.  2.  3.]
# #  [ 4. nan  6.]
# #  [ 7.  8. nan]]

# filled = np.genfromtxt("messy.csv", delimiter=",", filling_values=0)
# print(filled)
# # [[1. 2. 3.]
# #  [4. 0. 6.]
# #  [7. 8. 0.]]

# print(np.nanmean(data))        # 4.428571428571429 — mean that ignores nan
