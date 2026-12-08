
import pandas as pd


##################----------------  Pandas DataFrames  --------------------####################

#  Pandas DataFrames are two dimensional data structure, like two dimensional array or  a table contianing rows and columns.


# data = {
#     "Duration": [20, 40, 70],
#     "calories": [420, 220, 150]
# }


# df = pd.DataFrame(data)

# print(df)









##################----------------  Locate Rows  --------------------####################

#  As DateFrames is like a table  with rows and columns.  Pandas use  'loc' attribute to locate specified numbers of rows  


# data = {
#     "Duration": [20, 40, 70],
#     "calories": [420, 220, 150]
# }



# df = pd.DataFrame(data)

# print(df.loc[0])                  

# print(df.loc[[0, 1]])












##################----------------  Named Indexes  --------------------####################

#  With the index argument, you can name your own label/index



# data = {
#     "Duration": [20, 40, 70],
#     "calories": [420, 220, 150]
# }

  
# df = pd.DataFrame(data, index=["Day1", "Day2", "Day3"])  

# print(df)















##################----------------  Locate Named Indexes  --------------------####################

#  Use the named index in loc attribute to access the specifies row.




# data = {
#     "Duration": [20, 40, 70],
#     "calories": [420, 220, 150]
# }

  
# df = pd.DataFrame(data, index=["Day1", "Day2", "Day3"]) 

# print(df.loc["Day1"])

# print(df.loc[["Day1", "Day2"]])  