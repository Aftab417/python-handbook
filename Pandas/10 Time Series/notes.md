# 10 — Time Series Basics

Dates loaded from a CSV arrive as plain **strings** — you cannot sort them chronologically, subtract them, or group them by month. Converting them to real datetime values unlocks the whole time toolbox. The examples use the `ORDERDATE` column of the sales dataset:

```python
import pandas as pd

df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")
```

## `to_datetime` — strings to real dates

`pd.to_datetime` turns an object column like `"2/24/2003 0:00"` into dtype **`datetime64[ns]`**:

```python
df["ORDERDATE"] = pd.to_datetime(df["ORDERDATE"], format="%m/%d/%Y %H:%M")
df["ORDERDATE"].min(), df["ORDERDATE"].max()   # real chronological min/max
```

- Passing an explicit **`format=`** is faster and safe against ambiguity (`03/04/2003` — March 4 or April 3?). Without it, pandas infers from the data.
- **`errors="coerce"`** turns unparseable strings into `NaT` (the datetime `NaN`) instead of raising — the same trick as `to_numeric` in the cleaning chapter.
- When *reading* the file you can shortcut: `pd.read_csv(..., parse_dates=["ORDERDATE"])`.

## The `.dt` accessor

Like `.str` for text columns, **`.dt`** exposes the parts of a datetime column — each returning a full Series:

```python
df["ORDERDATE"].dt.year          # 2003, 2003, ...
df["ORDERDATE"].dt.month         # 1-12
df["ORDERDATE"].dt.month_name()  # "February", ...
df["ORDERDATE"].dt.day_name()    # "Monday", ...
```

These plug straight into grouping:

```python
df.groupby(df["ORDERDATE"].dt.year)["SALES"].sum()    # yearly revenue
```

## Filtering and slicing by date

With a datetime column, boolean masks work — and pandas compares date **strings** correctly against datetime values:

```python
y2004 = df[df["ORDERDATE"].dt.year == 2004]
h1 = df[(df["ORDERDATE"] >= "2004-01-01") & (df["ORDERDATE"] < "2004-07-01")]
```

Moving the dates **into the index** unlocks the more elegant partial-string slicing:

```python
df = df.set_index("ORDERDATE").sort_index()   # sort_index() matters!

df.loc["2004"]                  # every row from 2004
df.loc["2004-11"]["SALES"].sum()  # November 2004 revenue
df.loc["2004-01":"2004-06"]     # first half of 2004 — both ends inclusive
```

A DataFrame whose index is datetime64 has a **`DatetimeIndex`** — the key that also enables `resample` below.

## `resample` — regroup by time period

`resample` is *groupby for time*: it buckets rows into calendar periods and aggregates each bucket.

```python
monthly = df["SALES"].resample("ME").sum()     # monthly revenue
df["SALES"].resample("QE").sum()               # quarterly
df["SALES"].resample("YE").agg(["sum", "mean", "count"])
```

| Rule | Meaning |
|---|---|
| `"D"` | calendar day |
| `"W"` | week |
| `"ME"` | month end (`"M"` in pandas older than 2.2) |
| `"QE"` | quarter end (was `"Q"`) |
| `"YE"` | year end (was `"Y"`) |

Notes:

- Requires a `DatetimeIndex` — or point it at a column: `df.resample("ME", on="ORDERDATE")["SALES"].sum()`.
- Empty periods still appear in the output (as `0` for `sum`, `NaN` for `mean`) — unlike `groupby`, `resample` keeps the calendar continuous.

## `rolling` — moving averages

Monthly numbers jump around; a **rolling mean** smooths them. `rolling(3)` looks at each value plus the two before it:

```python
smooth = monthly.rolling(3).mean()             # 3-month moving average
```

The first two values are `NaN` — not enough history yet. `rolling(3, min_periods=1).mean()` uses whatever is available instead. Any aggregation works: `.rolling(3).sum()`, `.max()`, `.std()`.

## `shift` — compare with the previous period

`shift(1)` moves every value down one row, so each month can "see" the month before:

```python
report = pd.DataFrame({"sales": monthly})
report["prev_month"] = report["sales"].shift(1)
report["change"] = report["sales"] - report["prev_month"]
report["pct_change"] = report["sales"].pct_change()   # shortcut for the ratio
```

`shift(-1)` looks *forward*; `shift(12)` on monthly data compares with the same month last year (year-over-year).

## Common pitfalls

- **Forgetting the conversion.** String dates sort alphabetically — `"10/01/2004"` before `"2/24/2003"` — and `.dt` raises `AttributeError: Can only use .dt accessor with datetimelike values`. Convert first, always.
- **Ambiguous day/month order.** `pd.to_datetime` guesses month-first by default; for `24/02/2003`-style data pass `dayfirst=True` or an explicit `format=`.
- **Slicing an unsorted DatetimeIndex.** `df.loc["2004-01":"2004-06"]` needs `sort_index()` first — unsorted indexes raise or return nonsense.
- **`resample` without a DatetimeIndex** raises `TypeError: Only valid with DatetimeIndex...` — set the index or use `on="column"`.
- **Frequency alias versions.** Pandas 2.2+ wants `"ME"`/`"QE"`/`"YE"`; older code and tutorials use `"M"`/`"Q"`/`"Y"`. If you see a `FutureWarning` or `ValueError` about frequency, this is why.
- **`loc` date slices are inclusive on both ends** — `["2004-01":"2004-06"]` *includes* all of June, unlike Python list slicing.

## Try it

1. Convert `ORDERDATE`, set it as the (sorted) index, and compute total `SALES` per month. Which single month was the all-time best?
2. Compute quarterly revenue and compare it with `df.groupby(["YEAR_ID", "QTR_ID"])["SALES"].sum()` — the numbers should agree.
3. Add a 3-month rolling mean next to the monthly totals and find where the smoothed curve peaks.
4. Using `shift(12)`, compute year-over-year monthly growth for 2004 — which months beat the same month of 2003?
