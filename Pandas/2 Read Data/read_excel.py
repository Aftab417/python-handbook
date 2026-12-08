
import pandas as pd
 

################--------------   Reading exel Data  ------------------###################

# We can read exel sheet data by following method.

# df = pd.read_excel("clean_practice_data.xlsx")

# print(df)










##############---------------  head()   method  -----------------##################

# # By this method we can read the specified number of rows in our data in head.


# df = pd.read_excel("practice_data.xlsx")

# print(df.head(2))

# print(df.head(3))

# print(df.head())          # if we don't define number it will show first 5 rows











##############---------------  tail()   method  -----------------##################


# By this method we can read specified numbers of rows in lower tail portion of data.


# df = pd.read_excel("practice_data.xlsx")

# print(df.tail(2))

# print(df.tail(3))

# print(df.tail())












################--------------   to_string()  method  ------------------###################


# df = pd.read_excel("practice_data.xlsx")

# print(df.to_string())