# 08 — GroupBy and Aggregation

`groupby` answers "per-group" questions: total sales *per product line*, average order *per country*. The mental model is **split-apply-combine**:

1. **Split** the rows into groups by the values of one or more key columns.
2. **Apply** an aggregation to each group (`sum`, `mean`, `count`, ...).
3. **Combine** the results into a new Series or DataFrame — one row per group.

The examples use the sales dataset from the Pandas folder root:

```python
import pandas as pd

df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
```

## One key, one aggregation

```python
df.groupby("PRODUCTLINE")["SALES"].sum()     # total sales per product line
df.groupby("COUNTRY")["SALES"].mean()        # average order-line value per country
```

Read it left to right: *group the rows by PRODUCTLINE, take each group's SALES column, sum it*. The result is a **Series** whose index is the group key. `df.groupby("PRODUCTLINE")` alone computes nothing — it is a lazy `GroupBy` object waiting for an aggregation.

## Multiple keys

Pass a list — one group per *combination*, and the result gets a **MultiIndex**:

```python
result = df.groupby(["COUNTRY", "PRODUCTLINE"])["SALES"].sum()
result.loc["France"]        # drill into one country
flat = result.reset_index() # back to ordinary columns: COUNTRY, PRODUCTLINE, SALES
```

`reset_index()` is the standard escape hatch when the MultiIndex gets in the way of further work.

## Several aggregations at once — `agg`

A list applies every function to the selected column:

```python
df.groupby("PRODUCTLINE")["SALES"].agg(["sum", "mean", "count"])
```

A **dict** applies different functions to different columns:

```python
df.groupby("PRODUCTLINE").agg({"SALES": "sum", "QUANTITYORDERED": "mean"})
```

**Named aggregation** — `keyword=(column, function)` — lets you pick the output column names, which beats untangling auto-generated ones later:

```python
summary = df.groupby("PRODUCTLINE").agg(
    total_sales=("SALES", "sum"),
    avg_sale=("SALES", "mean"),
    orders=("ORDERNUMBER", "nunique"),
)
```

Any of these accept your own function too: `agg(spread=("SALES", lambda s: s.max() - s.min()))`.

## `size` vs `count`

Two similar-sounding methods, different questions:

| Method | Measures | Missing values | Result |
|---|---|---|---|
| `size()` | rows per group | **included** | one number per group |
| `count()` | non-missing values | **excluded** | one number per group *per column* |

```python
df.groupby("COUNTRY").size()     # how many order lines per country
df.groupby("COUNTRY").count()    # ADDRESSLINE2 counts far lower — it is mostly NaN
```

If you just want "how many rows in each group", `size()` is the honest answer.

## `transform` — group result, original shape

`agg` shrinks each group to one row. **`transform`** computes per group but broadcasts the answer back onto **every original row**, so the result has the same length as `df` — perfect for comparison columns:

```python
df["country_total"] = df.groupby("COUNTRY")["SALES"].transform("sum")
df["share_of_country"] = df["SALES"] / df["country_total"]
```

Each row now knows its country's total and its own share of it. The same trick powers group-wise cleaning, e.g. filling missing values with the *group* mean instead of the global mean:

```python
df["SALES"] = df["SALES"].fillna(df.groupby("PRODUCTLINE")["SALES"].transform("mean"))
```

## Sorting results

`groupby` sorts the output by the **group key**, not by the aggregated value. Rank by value afterwards:

```python
totals = df.groupby("COUNTRY")["SALES"].sum()
totals.sort_values(ascending=False)   # biggest markets first
totals.nlargest(5)                    # top 5 shortcut
totals.nsmallest(3)
```

For a DataFrame result, `sort_values("total_sales", ascending=False)` works the same way.

## Common pitfalls

- **`df.groupby("X")` alone does nothing** — it returns a lazy `GroupBy` object. No aggregation, no numbers.
- **`count` is not `size`.** `count` skips `NaN` per column; a column full of missing values "shrinks" mysteriously. Use `size()` for row counts.
- **Aggregating text columns.** `df.groupby("COUNTRY").sum()` may fail or produce nonsense on object columns — select the numeric columns you actually want (or pass `numeric_only=True`).
- **Expecting results ordered by value.** Output is sorted by group key; call `sort_values` on the result. (`sort=False` in `groupby` keeps first-seen order instead.)
- **Reaching for `apply` when `transform` fits.** `groupby(...).apply(f)` is slow and shape-surprising; for "same length as the input" work, `transform` is faster and clearer.
- **Losing the key into the index.** After `groupby("COUNTRY")...`, `COUNTRY` is the *index* of the result, not a column — `reset_index()` (or `groupby(..., as_index=False)`) brings it back.

## Try it

1. Total `SALES` per `YEAR_ID`, then per (`YEAR_ID`, `QTR_ID`) — which quarter of which year was the best?
2. With named aggregation, build a per-`DEALSIZE` table: total sales, mean sales, and the number of distinct customers (`CUSTOMERNAME`, `"nunique"`).
3. Add a `pct_of_line` column: each row's `SALES` divided by the total sales of its `PRODUCTLINE` (use `transform`). Check that the column sums to 1.0 within each product line.
4. Find the top 3 `CUSTOMERNAME` by total sales using `nlargest`.
