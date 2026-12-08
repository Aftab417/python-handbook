
import pandas as pd


##################----------------  GroupBy and Aggregation  ------------------###############

#  groupby answers questions like "total sales PER product line" or
#  "average pulse PER duration". The pattern is Split-Apply-Combine:

#  1. SPLIT the rows into groups by the values of one or more key columns.
#  2. APPLY an aggregation to each group (sum, mean, count, ...).
#  3. COMBINE the results into a new Series or DataFrame (one row per group).

#  Sections below use sales_data_sample.csv from the Pandas folder root
#  (needs encoding="latin1"), so run this file from that folder.




##################----------------  Single key, single aggregation  ------------------###############


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# print(df.groupby("PRODUCTLINE")["SALES"].sum())        # total sales per product line
# print(df.groupby("COUNTRY")["SALES"].mean())           # average order-line value per country
# print(df.groupby("PRODUCTLINE")["QUANTITYORDERED"].max())




##################----------------  Multiple keys  ------------------###############

#  Pass a list of columns -> one group per combination, MultiIndex result.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# result = df.groupby(["COUNTRY", "PRODUCTLINE"])["SALES"].sum()
# print(result)
# print(result.loc["France"])                  # drill into one country

# flat = result.reset_index()                  # back to ordinary columns
# print(flat.head())




##################----------------  Several aggregations at once:  agg()  ------------------###############


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

#  agg with a list -> every function applied to the selected column:

# print(df.groupby("PRODUCTLINE")["SALES"].agg(["sum", "mean", "count"]))


#  agg with a dict -> different functions for different columns:

# print(df.groupby("PRODUCTLINE").agg({"SALES": "sum", "QUANTITYORDERED": "mean"}))




##################----------------  Named aggregation  ------------------###############

#  keyword = (column, function)  ->  you choose the output column names.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# summary = df.groupby("PRODUCTLINE").agg(
#     total_sales=("SALES", "sum"),
#     avg_sale=("SALES", "mean"),
#     orders=("ORDERNUMBER", "nunique"),
# )
# print(summary)




##################----------------  size() vs count()  ------------------###############

#  size()  -> number of rows in each group (missing values included).
#  count() -> number of NON-missing values, per column.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# print(df.groupby("COUNTRY").size())              # one number per country
# print(df.groupby("COUNTRY").count())             # per-column counts; ADDRESSLINE2 is much lower (NaNs)




##################----------------  transform():  group result, original shape  ------------------###############

#  agg shrinks to one row per group. transform broadcasts the group value
#  back onto EVERY original row -> perfect for creating comparison columns.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# df["country_total"] = df.groupby("COUNTRY")["SALES"].transform("sum")
# df["share_of_country"] = df["SALES"] / df["country_total"]

# print(df[["COUNTRY", "SALES", "country_total", "share_of_country"]].head(10))




##################----------------  Sorting results  ------------------###############

#  groupby sorts by the GROUP KEY. To rank by the aggregated value, sort afterwards.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# totals = df.groupby("COUNTRY")["SALES"].sum()

# print(totals.sort_values(ascending=False))       # biggest markets first
# print(totals.nlargest(5))                        # top 5 shortcut
# print(totals.nsmallest(3))                       # bottom 3
