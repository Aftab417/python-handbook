

import pandas as pd

###################----------------   Pandas Series   -------------------#####################

#  A pandas series is like a column in a table.  
#  It's a one dimensional array holding data of any type.



# a = [1, 2, 7, 9]

# myvar = pd.Series(a) 

# print(myvar)






# b = ["2", "aftab", "ali", 2, 6]

# print(pd.Series(b))










###################----------------   Labels   -------------------#####################

#  If nothing else is specified, the values are labeled with their index number. First value has index 0, second value 
#  has index 1 and so on...    label can use to acces specified value .


# c = ["ali", "ahmad", "taha", "ubaid", "zakria"]


# print(pd.Series(c[0]))

# print(pd.Series(c[3]))

# print(pd.Series(c[4]))












###################----------------  Create Labels   -------------------#####################

#  With  'index' argument we can name our own labels. 


# c = ["ali", "ahmad", "taha", "ubaid", "zakria"]

# myvar = pd.Series(c, index= ["a", "b", "x", "y", "z"])
# print(myvar)




# #  Now we can access values by our own labels.

# print(pd.Series(myvar["x"]))












###################----------------  Key/Value as Series   -------------------#####################

#  We can use key value data like dictionary as Series  



# calories = {"Day1": 420, "Day2": 320, "Day3": 220}

# myvar = pd.Series(calories)

# print(myvar)







#  To select only some of itmes, use index argument and specify the items you want to include in your series.


# calories = {"Day1": 420, "Day2": 320, "Day3": 220}

# myvar = pd.Series(calories, index=["Day1", "Day2"])

# print(myvar)