
import pandas as pd


##################----------------  Time Series Basics  ------------------###############

#  Dates loaded from CSV arrive as plain STRINGS. Converting them to real
#  datetime values unlocks a whole toolbox:

#  pd.to_datetime()  -> convert strings to datetime64
#  .dt accessor      -> pull out year, month, weekday, ...
#  DatetimeIndex     -> date slicing with loc["2004-01":"2004-06"]
#  resample()        -> regroup by time period (daily -> monthly, ...)
#  rolling()         -> moving averages
#  shift()           -> compare each period with the previous one

#  Sections below use sales_data_sample.csv (ORDERDATE column, needs
#  encoding="latin1"). Run this file from the Pandas folder root.




##################----------------  to_datetime():  strings -> real dates  ------------------###############


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

# print(df["ORDERDATE"].head())              # object dtype: "2/24/2003 0:00"

# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")

# print(df["ORDERDATE"].head())              # datetime64[ns]
# print(df["ORDERDATE"].min(), "->", df["ORDERDATE"].max())

#  Without format= pandas infers (slower, riskier with ambiguous dates).
#  errors="coerce" turns unparseable strings into NaT instead of raising.




##################----------------  The .dt accessor  ------------------###############

#  Like .str for text, .dt exposes date parts of a datetime column.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")

# print(df["ORDERDATE"].dt.year.head())
# print(df["ORDERDATE"].dt.month.head())
# print(df["ORDERDATE"].dt.month_name().head())
# print(df["ORDERDATE"].dt.day_name().head())

# df["year"] = df["ORDERDATE"].dt.year
# print(df.groupby("year")["SALES"].sum())         # yearly revenue




##################----------------  Filtering by date  ------------------###############


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")

#  Boolean masks — date strings are compared correctly against datetime64:

# y2004 = df[df["ORDERDATE"].dt.year == 2004]
# print(len(y2004))

# h1_2004 = df[(df["ORDERDATE"] >= "2004-01-01") & (df["ORDERDATE"] < "2004-07-01")]
# print(len(h1_2004))




##################----------------  DatetimeIndex and date slicing  ------------------###############

#  Put the dates INTO the index (and sort!) to unlock partial-string slicing.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")

# df = df.set_index("ORDERDATE").sort_index()

# print(df.loc["2004"].head())                     # everything from 2004
# print(df.loc["2004-11"]["SALES"].sum())          # November 2004 revenue
# print(df.loc["2004-01":"2004-06"].shape)         # first half of 2004 (inclusive)




##################----------------  resample():  regroup by time period  ------------------###############

#  resample is groupby for time: it buckets rows into periods.
#  "ME" = month end, "QE" = quarter end, "YE" = year end, "W" = weekly.
#  (Older pandas < 2.2 used "M", "Q", "Y" for the same thing.)


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")
# df = df.set_index("ORDERDATE").sort_index()

# monthly = df["SALES"].resample("ME").sum()       # monthly revenue
# print(monthly)

# print(df["SALES"].resample("QE").sum())          # quarterly
# print(df["SALES"].resample("YE").agg(["sum", "mean", "count"]))

#  Without a DatetimeIndex, point resample at the column:  df.resample("ME", on="ORDERDATE")




##################----------------  rolling():  moving averages  ------------------###############

#  rolling(3) looks at each value plus the 2 before it -> smooths out spikes.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")
# monthly = df.set_index("ORDERDATE").sort_index()["SALES"].resample("ME").sum()

# smooth = monthly.rolling(3).mean()               # 3-month moving average
# print(pd.DataFrame({"monthly": monthly, "smooth_3m": smooth}))

#  The first 2 values are NaN (not enough history). min_periods=1 fills them
#  with what is available:  monthly.rolling(3, min_periods=1).mean()




##################----------------  shift():  compare with the previous period  ------------------###############

#  shift(1) moves every value down one row -> each month can see the month before.


# df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")
# monthly = df.set_index("ORDERDATE").sort_index()["SALES"].resample("ME").sum()

# report = pd.DataFrame({"sales": monthly})
# report["prev_month"] = report["sales"].shift(1)
# report["change"] = report["sales"] - report["prev_month"]
# report["pct_change"] = report["sales"].pct_change()      # shortcut for the ratio

# print(report.head(12))
