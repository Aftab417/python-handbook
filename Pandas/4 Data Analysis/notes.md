# 04 — Exploring and Analyzing Data

**Data analysis** means extracting patterns, insights, and trends from data to answer questions. Before any fancy modelling, you always run the same first questions against a fresh dataset:

- How many rows and columns are there?
- What type of data is in each column?
- Are there missing values?
- What are the min, max, mean, and spread of each numeric column?

Pandas answers all of these with a handful of methods. The examples use `data.csv` and `sample_Data.json` from the Pandas folder root.

## The first-look ritual

```python
import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())      # first 5 rows - did it parse correctly?
print(df.tail())      # last 5 rows - any junk at the end?
print(df.shape)       # (rows, columns)
print(df.columns)     # column names
print(df.dtypes)      # data type of each column
```

### `shape` and `columns` are attributes, not methods

Note there are **no parentheses**: `df.shape`, not `df.shape()`. `shape` returns a tuple `(rows, columns)` — first value rows, second value columns. `columns` returns the column names.

## `info()` — structure and missing values

```python
df = pd.read_csv("data.csv")
print(df.info())
```

`info()` prints, per column: the name, the count of **non-null** values, and the dtype, plus total memory usage. It is the fastest way to spot missing data — if the DataFrame has 169 rows but a column shows `164 non-null`, five values are missing.

```python
df = pd.read_json("sample_Data.json")
print(df.info())
```

## `describe()` — summary statistics

```python
df = pd.read_csv("data.csv")
print(df.describe())
```

For every **numeric** column you get: `count`, `mean`, `std` (standard deviation), `min`, the 25/50/75 percent quartiles, and `max`. Two habits:

- Sanity-check `min` and `max` — impossible values (a Duration of 450 minutes, an age of 300) jump out here first.
- To summarize non-numeric columns too, use `df.describe(include="all")` — text columns then show `count`, `unique`, `top` (most frequent value), and `freq`.

## `value_counts()` — what values appear, and how often

Works on a single column (a Series). Perfect for categorical data:

```python
df = pd.read_json("sample_Data.json")
print(df["category"].value_counts())            # counts per category, descending
print(df["category"].value_counts(normalize=True))  # proportions instead of counts
```

Related helpers:

```python
print(df["category"].unique())    # array of distinct values
print(df["category"].nunique())   # how many distinct values
```

## `sort_values()` — ordering rows

```python
df = pd.read_csv("data.csv")

print(df.sort_values("Calories"))                          # ascending (default)
print(df.sort_values("Calories", ascending=False).head())  # top 5 by Calories
print(df.sort_values(["Duration", "Calories"]))            # tie-break by second column
```

`sort_values` returns a **new** sorted DataFrame; the original is unchanged unless you reassign or pass `inplace=True`.

## `groupby()` — split, apply, combine

`groupby` answers questions of the form "*per group*, what is the ...?". It splits rows into groups by a column's values, applies an aggregation to each group, and combines the results:

```python
df = pd.read_csv("data.csv")

print(df.groupby("Duration")["Calories"].mean())   # avg calories per duration
print(df.groupby("Duration")["Pulse"].max())       # max pulse per duration
print(df.groupby("Duration").size())               # rows per group
```

Several aggregations at once with `agg`:

```python
print(df.groupby("Duration")["Calories"].agg(["count", "mean", "min", "max"]))
```

## Single-column statistics

Every numeric Series has the aggregation methods directly:

```python
col = df["Calories"]
print(col.mean(), col.median(), col.std())
print(col.min(), col.max(), col.sum())
```

And `corr()` shows pairwise correlation between numeric columns — values near 1 or -1 mean strongly related, near 0 means unrelated:

```python
print(df.corr(numeric_only=True))
```

## Common pitfalls

- **`describe()` skips non-numeric columns silently.** If a column you expected is missing from the output, either it is text, or (worse) numbers were parsed as strings — check `df.dtypes`.
- **`shape` and `columns` with parentheses** raises `TypeError: 'tuple' object is not callable` (or similar) — they are attributes.
- **`info()` prints and returns `None`.** `x = df.info()` gives you `None`, not the summary.
- **`groupby` without an aggregation does nothing visible.** `df.groupby("Duration")` is a lazy GroupBy object — you must follow it with `.mean()`, `.size()`, `.agg(...)`, etc.
- **`mean()` on an object column fails.** Fix the dtype first (chapter 06) rather than working around it.

## Try it

1. Load `data.csv` and answer, in code: how many rows, which columns, any missing values?
2. Find the 5 workouts that burned the most calories.
3. Using `sample_Data.json`: how many products per `category`, and what is the average `price` per category?
