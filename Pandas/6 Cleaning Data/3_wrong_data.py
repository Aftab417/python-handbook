
import pandas as pd


##################--------------  Removing wrong values in cell  -----------------####################

#  Sometime we obsrve wrong data in data sets.  There are two methods to solve this problem.
#  1. Replace it with correct value.   2. Remove that row.




################--------------  Replacing wrong values in cell with correct one  -----------------##################

#  In our data there is wron value in row=7, "Duration" column.


# df = pd.read_csv("wrong_data.csv")

# df.loc[7, "Duration"] = 45

# print(df)






# We can iterate on a column to check values.

# df = pd.read_csv("wrong_data.csv")

# for x in df.index:
#     if df.loc[x, "Duration"] > 120:
#         df.loc[x, "Duration"] = 120

# print(df)












################--------------  Removing Rows with wrong data  -----------------##################


# df = pd.read_csv("wrong_data.csv")

# for x in df.index:
#     if df.loc[x, "Duration"] > 120:
#         df.drop(x, inplace=True)
# print(df)