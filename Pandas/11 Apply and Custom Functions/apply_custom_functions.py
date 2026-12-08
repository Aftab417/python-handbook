
import pandas as pd
import numpy as np


##################----------------  apply, map and Custom Functions  ------------------###############

#  When no built-in method does what you need, you can run YOUR OWN function
#  over the data:

#  Series.map()       -> element by element (dict lookup or function)
#  Series.apply()     -> element by element (function, extra args allowed)
#  DataFrame.apply()  -> whole rows or whole columns (axis=0 / axis=1)
#  DataFrame.map()    -> every single cell (pandas 2.1+; formerly applymap)

#  BUT: vectorized operations (.str, .dt, arithmetic, np.where) are faster
#  and clearer — reach for apply LAST, not first.


#  Shared DataFrame used by the sections below (keep uncommented).

df = pd.DataFrame({
    "name": ["Ali", "Ahmad", "Taha", "Haider", "Ubaid"],
    "age": [20, 22, 34, 19, 16],
    "salaries": [40000, 50000, 35000, 60000, 58000],
    "city": ["Lahore", "Karachi", "Islamabad", "Multan", "Lahore"],
})




##################----------------  Series.map()  with a dict  ------------------###############

#  map is a lookup table: each value is replaced by its dict entry.
#  Values missing from the dict become NaN.


# province = {"Lahore": "Punjab", "Multan": "Punjab", "Karachi": "Sindh"}

# df["province"] = df["city"].map(province)
# print(df)                        # Islamabad -> NaN (not in the dict)




##################----------------  Series.map()  with a function  ------------------###############


# print(df["name"].map(len))                       # length of each name
# print(df["salaries"].map(lambda s: s / 1000))    # thousands




##################----------------  Series.apply()  ------------------###############

#  Like map with a function, but can pass extra arguments to your function.


# def grade(salary, cutoff):
#     if salary >= cutoff:
#         return "high"
#     return "low"

# df["band"] = df["salaries"].apply(grade, cutoff=50000)
# print(df)




##################----------------  DataFrame.apply()  axis=0:  per column  ------------------###############

#  The function receives one whole COLUMN (a Series) at a time.


# print(df[["age", "salaries"]].apply(lambda col: col.max() - col.min()))




##################----------------  DataFrame.apply()  axis=1:  per row  ------------------###############

#  The function receives one whole ROW at a time -> combine several columns.


# def describe_row(row):
#     return f"{row['name']} ({row['age']}) earns {row['salaries']}"

# df["summary"] = df.apply(describe_row, axis=1)
# print(df["summary"])




##################----------------  DataFrame.map():  every cell  ------------------###############

#  Elementwise over the WHOLE DataFrame (pandas 2.1+; older name: applymap).


# text = df[["name", "city"]]
# print(text.map(str.upper))




##################----------------  Vectorized alternatives:  .str and .dt  ------------------###############

#  Most "loop over strings/dates" jobs already exist as accessors.


# print(df["name"].str.upper())        # instead of df["name"].apply(str.upper)
# print(df["name"].str.len())          # instead of df["name"].map(len)
# print(df["city"].str.contains("a"))

# dates = pd.to_datetime(pd.Series(["2024-01-15", "2024-06-30"]))
# print(dates.dt.month_name())         # instead of dates.apply(lambda d: d.month_name())




##################----------------  When NOT to use apply  ------------------###############

#  apply runs a Python function once per element/row — slow on big data.
#  Prefer vectorized column arithmetic and np.where / masks.


#  Bad  (row-by-row Python):
# df["raise"] = df["salaries"].apply(lambda s: s * 1.10)

#  Good (one vectorized operation):
# df["raise"] = df["salaries"] * 1.10


#  Bad:
# df["band"] = df["salaries"].apply(lambda s: "high" if s >= 50000 else "low")

#  Good (vectorized condition):
# df["band"] = np.where(df["salaries"] >= 50000, "high", "low")


#  Rule of thumb:
#  1. built-in method / arithmetic    2. .str / .dt accessor
#  3. np.where or boolean masks      4. only then map/apply
