
import pandas as pd


###################--------------  Removing Duplicates rows in DataFrames  ----------------#####################

#  Sometimes there may duplicates rows in our data sets. To solve this problem we take two steps
#  1. Discover Duplicates rows,    2. Remove Duplicates Rows.





###################--------------  Discover Duplicated rows " duplicated()" ----------------#####################

#  This method return "True" for each row if it is duplicated otherwise "False"


# df = pd.read_csv("wrong_data.csv") 

# print(df.duplicated())












###################--------------  Removing Duplicated rows "drop_duplicates()" ----------------#####################

#  This method remove the duplicated rows in DataFrames.




# df = pd.read_csv("wrong_data.csv")

# df.drop_duplicates(inplace=True)

# print(df)









