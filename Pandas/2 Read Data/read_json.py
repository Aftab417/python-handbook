import pandas as pd


##############-------------------  reading json Data  ----------------------######################

# Big Data sets are often stored and extracted as json.



# df = pd.read_json("sample_Data.json")
# print(df)












##############---------------  head()   method  -----------------##################

# # By this method we can read the specified number of rows in our data in head.


# df = pd.read_json("sample_Data.json")

# print(df.head(7))

# print(df.head(13))

# print(df.head())          # if we don't define number it will show first 5 rows











##############---------------  tail()   method  -----------------##################


# By this method we can read specified numbers of rows in lower tail portion of data.


# df = pd.read_json("sample_Data.json")

# print(df.tail(4))

# print(df.tail(23))

# print(df.tail())
















##############-------------------  to_string()  method  ----------------------######################

# this method show all the date not only last few line. 




# df = pd.read_json("sample_Data.json")

# print(df.to_string())