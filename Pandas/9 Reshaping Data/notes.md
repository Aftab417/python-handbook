# 09 — Reshaping Data (pivot, pivot_table, melt)

The same data can be laid out two ways. **Long** format has one row per observation; **wide** format has one row per entity and one column per variable:

```text
LONG                                WIDE
city     month  temp                month    Feb  Jan  Mar
Lahore   Jan    12                  city
Lahore   Feb    15                  Karachi   20   18   24
Lahore   Mar    21                  Lahore    15   12   21
Karachi  Jan    18
...
```

Long is what `groupby` and most tools want; wide is what humans want to read. Reshaping converts between them: **`pivot`** / **`pivot_table`** go long to wide, **`melt`** goes wide back to long, **`crosstab`** builds quick frequency tables, and **`.T`** flips rows and columns.

```python
import pandas as pd

long_df = pd.DataFrame({
    "city": ["Lahore", "Lahore", "Lahore", "Karachi", "Karachi", "Karachi"],
    "month": ["Jan", "Feb", "Mar", "Jan", "Feb", "Mar"],
    "temp": [12, 15, 21, 18, 20, 24],
})
```

## `pivot` — long to wide

Three questions, three parameters: **`index`** (what each result row represents), **`columns`** (whose values become new column names), **`values`** (what fills the cells):

```python
wide = long_df.pivot(index="city", columns="month", values="temp")
```

`pivot` does **no aggregation** — it only rearranges. If any (index, columns) pair occurs more than once, it raises `ValueError: Index contains duplicate entries, cannot reshape`, because it would not know which value to put in the cell.

## `pivot_table` — pivot plus aggregation

Real data usually *has* duplicates: the sales file holds many rows per country and year. **`pivot_table`** groups the duplicates and aggregates them with **`aggfunc`** (default `"mean"`):

```python
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")

table = df.pivot_table(index="COUNTRY", columns="YEAR_ID",
                       values="SALES", aggfunc="sum")
```

Combinations that never occur (a country with no sales in 2005) come out as `NaN`. Two useful extras:

```python
table = df.pivot_table(index="COUNTRY", columns="YEAR_ID", values="SALES",
                       aggfunc="sum", fill_value=0, margins=True)
```

- **`fill_value=0`** replaces the `NaN` holes in the result.
- **`margins=True`** adds an `All` row and column of totals.

`index` can be a list (`["COUNTRY", "PRODUCTLINE"]`) for a MultiIndex result, and `aggfunc` accepts anything `agg` does: `"count"`, `"median"`, a list, or a dict per value column.

| | `pivot` | `pivot_table` |
|---|---|---|
| Duplicated (index, columns) pairs | raises | aggregated with `aggfunc` |
| Aggregation | never | `aggfunc` (default `"mean"`) |
| Fill missing combinations | — | `fill_value` |
| Totals | — | `margins=True` |

A `pivot_table` is really a `groupby` in disguise: `df.groupby(["COUNTRY", "YEAR_ID"])["SALES"].sum().unstack()` gives the same numbers.

## `melt` — wide back to long

`melt` un-pivots: column names become *values* in a new `variable` column:

```python
wide = long_df.pivot(index="city", columns="month", values="temp").reset_index()

back = wide.melt(id_vars="city", var_name="month", value_name="temp")
```

- **`id_vars`** — columns to keep as identifiers (repeated down the long table).
- **`value_vars`** — which columns to melt (default: all the rest).
- **`var_name` / `value_name`** — names for the two new columns (defaults `variable` / `value`).

This is the standard fix for spreadsheet-style data that arrives with one column per year or month.

## `crosstab` — frequency tables

`pd.crosstab` counts how often each pair of values occurs — no prior DataFrame method needed, just two Series:

```python
pd.crosstab(df["PRODUCTLINE"], df["DEALSIZE"])                     # counts
pd.crosstab(df["PRODUCTLINE"], df["DEALSIZE"], normalize="index")  # row shares
pd.crosstab(df["PRODUCTLINE"], df["YEAR_ID"],
            values=df["SALES"], aggfunc="sum")                     # acts like pivot_table
```

`normalize` accepts `"index"` (rows sum to 1), `"columns"`, or `"all"`.

## Transpose — `.T`

`.T` flips rows and columns. The classic use is making a wide summary readable:

```python
df = pd.read_csv("data.csv")
df.describe().T      # one row per column: count, mean, std, min, ...
```

## Common pitfalls

- **`pivot` on data with duplicate (index, columns) pairs raises.** That error is a hint you wanted `pivot_table` with an explicit `aggfunc`.
- **Forgetting that `pivot_table` defaults to `"mean"`.** Summing sales? Say `aggfunc="sum"` — the silent mean looks plausible and is wrong.
- **`fill_value` fills holes in the *result*, not missing values in the input.** `NaN` in the source data is still skipped by the aggregation itself.
- **After pivoting, the group key is the index** and the column axis has a name (e.g. `YEAR_ID`). `reset_index()` and `table.columns.name = None` flatten it for saving.
- **Melting with the index as identity.** `melt` ignores the index — `reset_index()` first so the identifier survives as a real column in `id_vars`.
- **`margins=True` adds an `All` row** — remember to exclude it before sorting or plotting, or it dominates every chart.

## Try it

1. From `sales_data_sample.csv`, build a `PRODUCTLINE` x `YEAR_ID` table of total `SALES` with `fill_value=0` and `margins=True`. Which line grew every year?
2. Take that table (without margins), `reset_index()`, and `melt` it back to long format with columns `PRODUCTLINE`, `YEAR_ID`, `SALES`. Confirm the row count equals lines x years.
3. Use `crosstab` with `normalize="index"` to find, for each `COUNTRY`, the share of orders that are `Large` deals.
4. Run `df.describe().T` on `data.csv` and on the sales data — which layout do you find faster to scan, and why?
