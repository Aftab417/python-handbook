
import pandas as pd



####################-------------  Cleaning cell with wrong Format  ---------------##################

#  Cell with data of wrong format make it difficult or even impossible to analyze data.
#  To solve this problem we have two options, remove the rows,  or convert all cell in the column into same format.



#  In our data we have wrong format of date in our "Date" column. for this pandas provide ".to_datetime()" method.




# df = pd.read_csv("wrong_data.csv")

# df['Date'] = pd.to_datetime(df['Date'], format="mixed")

# print(df)









# Removing specified row:


# df = pd.read_csv("wrong_data.csv")

# df.dropna(subset= ["Date"], inplace=True)

# print(df)





 

























