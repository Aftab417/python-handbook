
import pandas as pd


#######################----------------  Cleaning Empty Cell  ------------------######################

# Empty cell can give you a wrong result when you analyze data. Following are the method to remove empty cell.




###############------------  Remove Rows  "dropna()"  --------------###################

# One way to deal with empty cell is to remove the rows that contain empty cell.


# df = pd.read_csv("wrong_data.csv")

# new_df = df.dropna()

# print(new_df)








# Note: By default dropna() method return new DF and don't change the origional data. if you want to chane the origional
#       DF , use  inplace=True  argument in dropna() method.
    

# df = pd.read_csv("wrong_data.csv")

# df.dropna(inplace=True)

# print(df)



 
 

###############------------  Remove Rows for specified column  "dropna()"  --------------###################


# df = pd.read_csv("wrong_data.csv")

# df.dropna(subset= ["Date"], inplace=True)

# print(df)





# df = pd.read_csv("wrong_data.csv")

# df.dropna(subset= ["Calories"], inplace=True)

# print(df)


 

 






###############------------  Replace Empty cell with new values  "fillna()"  --------------###################

# Another way to deal with empty cell is to insert a new calue instead.
# "fillna()" method allows us replace empty cell with a new value.


# df = pd.read_csv("wrong_data.csv")

# new_df = df.fillna(130)

# print(new_df)





# df = pd.read_csv("wrong_data.csv")

# df.fillna(130, inplace=True)

# print(df)











###############------------  Replace Empty cell For only specified column  "fillna()"  --------------################

#  In above example the value will replace all empty cells in the whole DataFrame.
#  To only replace empty cell for one column specify the column name.


# df = pd.read_csv("wrong_data.csv")

# df.fillna({"Calories": 130}, inplace=True)

# print(df)





# df = pd.read_csv("wrong_data.csv")

# df.fillna({"Date": "'2020/12/22'"}, inplace=True)

# print(df)












###############------------  Replace Empty cell with Mean value  "mean()",  "fillna()"  --------------################

#  Mean:  It is the average value (sum of all value divided by number of values.)

#  Another way to deal with empty cell is to calculate mean value of the cell with pandas built in method "mean()" and 
#  replace empty values for a specified column.



# df = pd.read_csv("wrong_data.csv")

# x = df["Calories"].mean()    

# df.fillna({"Calories": x}, inplace=True)

# print(df)





 
 

###############------------  Replace Empty cell with Median value  "median()",  "fillna()"  --------------################


#  Median:  The value in the middle, after you have sorted all value in ascending order.



# df = pd.read_csv("wrong_data.csv")

# x = df["Calories"].median()

# df.fillna({"Calories": x}, inplace=True)

# print(df)







###############------------  Replace Empty cell with Mode value  "mode()",  "fillna()"  --------------################

#  Mode :  The value that appears most frequently.


# df = pd.read_csv("wrong_data.csv")

# x = df["Calories"].mode()[0]

# df.fillna({"Calories": x}, inplace=True)

# print(df)