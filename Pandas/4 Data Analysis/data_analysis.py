
import pandas as pd


##################----------------  Analysing Data ------------------###############

# Data Analysis:  Extracting patterns, insight and treds from data to solve problem.


# By analysing data we can know:

#  How many rows and coloums are there in our data?
#  What tpes of data are present?
#  Is there any missing value in any column?
#  Min, Max, Mean, std, values of each column.

#  To Analyse data there are two methods in pandas.  info() &  describe() methods.








##################----------------  info()  Method   ------------------###############


# df = pd.read_json("sample_data.json")

# print(df.info())  





# df = pd.read_csv("data.csv")

# print(df.info())









 




##################----------------  describe()  Method   ------------------###############


# df = pd.read_csv("data.csv")

# print(df.describe())







# df = pd.read_json("sample_Data.json")

# print(df.describe())













##################----------------  shape() attribute   ------------------###############

# This will return two value,  first for rows and second for colums.



# df = pd.read_csv("data.csv")

# print(df.shape)











##################----------------  column()  attribute  ------------------###############

# This will give the names of all columns



# df = pd.read_csv("data.csv")

# print(df.columns)