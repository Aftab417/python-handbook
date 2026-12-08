
import pandas as pd


##################----------------  Reshaping Data (pivot, pivot_table, melt)  ------------------###############

#  The same data can be laid out two ways:

#  LONG  format -> one row per observation      (good for storage, groupby, plotting libs)
#  WIDE  format -> one row per entity, one column per variable   (good for humans, reports)

#  pivot / pivot_table  ->  long to wide
#  melt                 ->  wide back to long
#  crosstab             ->  quick frequency tables
#  .T / transpose()     ->  flip rows and columns


#  Shared long-format DataFrame used by several sections (keep uncommented).

long_df = pd.DataFrame({
    "city": ["Lahore", "Lahore", "Lahore", "Karachi", "Karachi", "Karachi"],
    "month": ["Jan", "Feb", "Mar", "Jan", "Feb", "Mar"],
    "temp": [12, 15, 21, 18, 20, 24],
})




##################----------------  pivot():  long -> wide  ------------------###############

#  index   -> what each row of the result represents
#  columns -> which column's values become the new column names
#  values  -> what fills the cells


# wide = long_df.pivot(index="city", columns="month", values="temp")
# print(wide)

#  pivot does NO aggregation. If any (index, columns) pair appears twice
#  it raises: "Index contains duplicate entries, cannot reshape".




##################----------------  pivot_table():  pivot + aggregation  ------------------###############

#  Real data usually HAS duplicates (many sales rows per country and year).
#  pivot_table groups them and aggregates with aggfunc (default: mean).


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# table = df.pivot_table(index="COUNTRY", columns="YEAR_ID", values="SALES", aggfunc="sum")
# print(table)                       # NaN where a country had no sales that year


#  fill_value replaces those holes, margins adds an "All" totals row/column:

# table = df.pivot_table(index="COUNTRY", columns="YEAR_ID", values="SALES",
#                        aggfunc="sum", fill_value=0, margins=True)
# print(table)


#  Multiple index keys work too:

# table = df.pivot_table(index=["COUNTRY", "PRODUCTLINE"], columns="YEAR_ID",
#                        values="SALES", aggfunc="sum", fill_value=0)
# print(table.head(12))




##################----------------  melt():  wide -> long  ------------------###############

#  melt un-pivots: column names become values in a "variable" column.


# wide = long_df.pivot(index="city", columns="month", values="temp").reset_index()

# back = wide.melt(id_vars="city", var_name="month", value_name="temp")
# print(back)                        # one row per (city, month) again

#  value_vars limits which columns get melted:

# print(wide.melt(id_vars="city", value_vars=["Jan", "Feb"],
#                 var_name="month", value_name="temp"))




##################----------------  crosstab():  frequency tables  ------------------###############

#  pd.crosstab counts how often each pair of values occurs.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# print(pd.crosstab(df["PRODUCTLINE"], df["DEALSIZE"]))                    # counts
# print(pd.crosstab(df["PRODUCTLINE"], df["DEALSIZE"], normalize="index")) # row percentages

#  With values= and aggfunc= it behaves like a compact pivot_table:

# print(pd.crosstab(df["PRODUCTLINE"], df["YEAR_ID"], values=df["SALES"], aggfunc="sum"))




##################----------------  Transposing:  df.T  ------------------###############

#  .T flips rows and columns. Handy when a summary is wider than it is tall.


# df = pd.read_csv("data.csv")

# print(df.describe())               # stats as rows, columns across
# print(df.describe().T)             # one row per column -> easier to scan
