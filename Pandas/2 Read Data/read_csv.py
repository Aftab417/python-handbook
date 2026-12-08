
import pandas as pd

# The best way to  store large datasets is to use csv (comma separated values)  


##############---------------  Rading csv file  -----------------##################



# df = pd.read_csv("data.csv")

# print(df)











##############---------------  encoding   attribute  -----------------##################


# # Sometimes during reading csv_file raise an issue of encoding. To solve this problem we manually pass the encoding method  "utf-8"  or  "latin1"


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")


# print(df)











##############---------------  head()   method  -----------------##################

# # By this method we can read the specified number of rows in our data in head.


# df = pd.read_csv("data.csv")

# print(df.head(10))

# print(df.head(20))

# print(df.head())          # if we don't define number it will show first 5 rows











##############---------------  tail()   method  -----------------##################


# By this method we can read specified numbers of rows in lower tail portion of data.


# df = pd.read_csv("data.csv") 

# print(df.tail(10))

# print(df.tail(20))

# print(df.tail())













##############---------------  to_string()   method  -----------------##################

# #  to_string() method return all the data in csv file. Without this method only first or last 5 line of code will be printed.


# df = pd.read_csv("data.csv")

# print(df.to_string())             













##############---------------  max_rows  -----------------##################

# # The number of rows returned is defined in pandas option setting. 
# # We can check our system maximum row by "pd.options.display.max_rows"  statement.


# print(pd.options.display.max_rows)      

# # In our case the number of maximum rows which can be returned  at a time is 60. Means if data exceeds from 60 row it will 
# # not print whole data without to_string method.













##############--------------- increasing max_rows  -----------------##################

# #  we can increase the number of max_rows with the same statement.

# pd.options.display.max_rows = 9999

# df = pd.read_csv("data.csv")

# print(df)



 










