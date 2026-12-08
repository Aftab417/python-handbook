# 06 — Cleaning Data

Real datasets are messy, and dirty cells silently poison every statistic you compute. Cleaning targets four problems, and `wrong_data.csv` (in the Pandas folder root) contains all of them on purpose:

| Problem | Example in `wrong_data.csv` | Main tools |
|---|---|---|
| Empty cells | missing `Calories` / `Date` values | `dropna()`, `fillna()` |
| Wrong format | dates stored as quoted strings | `to_datetime()`, `to_numeric()`, `astype()` |
| Wrong data | a `Duration` of 450 minutes | `loc` assignment, `replace()` |
| Duplicates | the same row appearing twice | `duplicated()`, `drop_duplicates()` |

## Empty cells

### Remove rows — `dropna()`

The simplest cure: drop any row that contains an empty cell (`NaN`).

```python
import pandas as pd

df = pd.read_csv("wrong_data.csv")
new_df = df.dropna()
print(new_df)
```

**By default `dropna()` returns a new DataFrame** and leaves the original unchanged. To modify the original in place, pass `inplace=True`:

```python
df = pd.read_csv("wrong_data.csv")
df.dropna(inplace=True)
```

### Drop rows only when a *specific* column is empty — `subset`

Dropping a row because *any* cell is empty can be too aggressive. `subset` restricts the check:

```python
df = pd.read_csv("wrong_data.csv")
df.dropna(subset=["Date"], inplace=True)       # drop only rows with no Date

df = pd.read_csv("wrong_data.csv")
df.dropna(subset=["Calories"], inplace=True)   # drop only rows with no Calories
```

### Replace empty cells — `fillna()`

Deleting rows throws away good data in the other columns. `fillna()` fills the holes instead:

```python
df = pd.read_csv("wrong_data.csv")
new_df = df.fillna(130)                # every empty cell in every column becomes 130
```

That is usually too blunt — filling a Date column with `130` makes no sense. Pass a **dict** to fill per column:

```python
df = pd.read_csv("wrong_data.csv")
df.fillna({"Calories": 130}, inplace=True)          # only Calories
df.fillna({"Date": "2020/12/22"}, inplace=True)     # only Date
```

### Fill with a statistic — mean, median, mode

A better fill value than an arbitrary constant is one computed from the column itself:

- **Mean** — the average (sum of values divided by their count).
- **Median** — the middle value once the column is sorted.
- **Mode** — the value that appears most frequently.

```python
df = pd.read_csv("wrong_data.csv")

x = df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True)

# median: x = df["Calories"].median()
# mode:   x = df["Calories"].mode()[0]    # mode() returns a Series -> take [0]
```

Median resists outliers better than mean (that 450-minute row would drag a mean). Mode is the right choice for categorical columns.

## Wrong format

Cells in the wrong format can make a column impossible to analyze. Two options: **convert** the whole column into one format, or **remove** the rows that cannot be converted.

### Dates — `to_datetime()`

In `wrong_data.csv` the `Date` column holds strings like `'2020/12/01'` — including literal quote characters. Clean the text, then convert:

```python
df = pd.read_csv("wrong_data.csv")

df["Date"] = df["Date"].str.strip("'")                # remove the stray quotes
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
print(df.dtypes)    # Date is now datetime64[ns]
```

- `errors="coerce"` turns anything unparseable into `NaT` (Not a Time, the datetime version of `NaN`) instead of raising.
- If the column mixes several date styles, `pd.to_datetime(df["Date"], format="mixed")` lets pandas infer per value (pandas 2.x).
- After coercing, unconvertible rows are simply missing dates — remove them with the tool you already know:

```python
df.dropna(subset=["Date"], inplace=True)
```

### Numbers — `to_numeric()` and `astype()`

The same pattern applies to numeric columns that arrived as text:

```python
df["Calories"] = pd.to_numeric(df["Calories"], errors="coerce")  # bad values -> NaN
df["Duration"] = df["Duration"].astype(int)                      # cast a clean column
```

Use `to_numeric` when the column might contain garbage (it can coerce); use `astype` only when you are sure every value converts, because it raises on the first failure.

## Wrong data

"Wrong format" is a type problem; **wrong data** is a value problem — the type is fine, the value is absurd. In `wrong_data.csv`, row 7 has `Duration` = 450 in a dataset where everything else is 30-60 minutes. Two fixes: replace the value, or remove the row.

### Replace one known cell

```python
df = pd.read_csv("wrong_data.csv")
df.loc[7, "Duration"] = 45
```

### Replace by rule

Fine for one cell — but for large datasets you want a rule, not a row number. The loop version from the rough notes:

```python
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.loc[x, "Duration"] = 120
```

The idiomatic (and much faster) vectorized version does the same thing with a boolean mask:

```python
df.loc[df["Duration"] > 120, "Duration"] = 120
```

For direct value substitutions, `replace()` is cleaner still:

```python
df["Duration"] = df["Duration"].replace(450, 45)
```

### Remove rows by rule

```python
df = pd.read_csv("wrong_data.csv")
for x in df.index:
    if df.loc[x, "Duration"] > 120:
        df.drop(x, inplace=True)

# vectorized equivalent: keep only the good rows
df = df[df["Duration"] <= 120]
```

## Duplicates

Duplicate rows are the same observation recorded twice — they inflate counts and skew every average. Two steps: **discover**, then **remove**.

### Discover — `duplicated()`

Returns `True` for every row that is an exact copy of an earlier row, otherwise `False`:

```python
df = pd.read_csv("wrong_data.csv")
print(df.duplicated())          # row 12 shows True (repeat of row 11)
print(df[df.duplicated()])      # show only the duplicated rows
```

### Remove — `drop_duplicates()`

```python
df = pd.read_csv("wrong_data.csv")
df.drop_duplicates(inplace=True)
```

Useful parameters:

```python
df.drop_duplicates(subset=["Date"])          # duplicate = same Date, ignore other columns
df.drop_duplicates(keep="last")              # keep the last copy instead of the first
```

## Common pitfalls

- **Forgetting that cleaning methods return copies.** `df.dropna()` alone changes nothing — either reassign (`df = df.dropna()`) or pass `inplace=True`. Reassignment is generally preferred in modern pandas.
- **`fillna(130)` on the whole DataFrame** fills *every* column, including dates and text. Use the per-column dict form.
- **`mode()` returns a Series, not a scalar** (there can be ties) — take `mode()[0]`.
- **`astype` on a dirty column raises.** Coerce with `to_numeric`/`to_datetime` first, handle the resulting `NaN`/`NaT`, then cast.
- **Order matters.** Convert formats before filling with `mean()` — a mean computed over an object-dtype column fails or lies.
- **After dropping rows, the index has gaps.** Harmless, but call `df.reset_index(drop=True)` if downstream code assumes 0, 1, 2, ...

## Try it

A full cleaning pipeline for `wrong_data.csv`:

1. Load it, run `df.info()` and `df.describe()`, and list every problem you can spot.
2. Fill missing `Calories` with the column median; strip quotes from `Date`, convert with `to_datetime`, drop rows with no date.
3. Cap `Duration` at 120 with a vectorized mask, drop duplicates, reset the index.
4. Save the result as `clean_data.csv` with `index=False`, read it back, and confirm `info()` shows no missing values.
