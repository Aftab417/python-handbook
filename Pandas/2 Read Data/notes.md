# 02 — Reading Data (CSV, Excel, JSON)

Real data rarely arrives as a Python dict — it comes in files. Pandas has a `read_*` function for each common format, and every one of them returns a **DataFrame**. The sample files used below (`data.csv`, `sales_data_sample.csv`, `practice_data.xlsx`, `sample_Data.json`) live in the root of the Pandas folder, so run your scripts from there.

| Format | Read function | Typical use |
|---|---|---|
| CSV | `pd.read_csv("data.csv")` | the workhorse for large plain-text datasets |
| Excel | `pd.read_excel("practice_data.xlsx")` | spreadsheets from business users |
| JSON | `pd.read_json("sample_Data.json")` | data from web APIs and big data exports |

## Reading CSV

**CSV** (comma-separated values) is a plain-text format and one of the most common ways to store and exchange large datasets.

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df)
```

The first line of the file is used as the column names (the header) by default, and pandas assigns the usual 0, 1, 2, ... row index.

### The `encoding` parameter

Sometimes `read_csv` raises a `UnicodeDecodeError` because the file was not saved as UTF-8 (common with exports from older Windows tools). Fix it by passing the encoding explicitly — `"utf-8"` is the default, `"latin1"` (or `"cp1252"`) handles most Western-European legacy files:

```python
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
print(df)
```

## Reading Excel

```python
df = pd.read_excel("practice_data.xlsx")
print(df)
```

- Requires the **openpyxl** package for `.xlsx` files: `pip install openpyxl`.
- By default only the **first sheet** is read. Pick another with `sheet_name`:

```python
df = pd.read_excel("practice_data.xlsx", sheet_name="Sheet1")
```

## Reading JSON

Big datasets are often stored or transferred as **JSON**, especially when they come from web APIs. A JSON array of objects maps naturally onto a DataFrame — each object becomes a row, each key a column:

```python
df = pd.read_json("sample_Data.json")
print(df)
```

`sample_Data.json` is a list of product records (`id`, `name`, `description`, `price`, `category`, `image`), so the result is one row per product.

If you already have the JSON loaded as a Python list of dicts (e.g., from `requests`), skip `read_json` and pass it straight to `pd.DataFrame(list_of_dicts)`.

## First look at what you loaded

These three methods work identically no matter which `read_*` function produced the DataFrame.

### `head()` — the first rows

```python
df = pd.read_csv("data.csv")
print(df.head(10))   # first 10 rows
print(df.head())     # no number -> first 5 rows
```

### `tail()` — the last rows

```python
print(df.tail(10))   # last 10 rows
print(df.tail())     # no number -> last 5 rows
```

`head()` tells you whether the columns and header were parsed correctly; `tail()` catches junk at the end of a file (footers, totals rows).

### `to_string()` — print everything

Printing a large DataFrame shows only the first and last 5 rows with `...` in between. `to_string()` returns the **entire** DataFrame as one string:

```python
print(df.to_string())
```

Use it deliberately — on a 100,000-row file it will flood your terminal.

## Display options: `max_rows`

How many rows `print(df)` shows before truncating is a pandas **option setting**. Check it:

```python
print(pd.options.display.max_rows)   # commonly 60
```

If the DataFrame has more rows than `max_rows`, printing truncates it. You can raise the limit:

```python
pd.options.display.max_rows = 9999

df = pd.read_csv("data.csv")
print(df)   # now prints in full (up to 9999 rows)
```

This changes a *display* setting for the whole session — the data itself is never truncated, only what gets printed.

## Common pitfalls

- **`FileNotFoundError` from relative paths.** `"data.csv"` is resolved against the current working directory, not the script's folder. Run scripts from the Pandas folder root, or build an absolute path.
- **Encoding errors are about the file, not your code.** If UTF-8 fails, try `encoding="latin1"` — do not edit the data by hand.
- **`head()` and `tail()` return new DataFrames**, they do not print by themselves — wrap them in `print()` in a script.
- **Everything in a CSV is text until parsed.** Pandas infers dtypes, and usually gets numbers right, but dates arrive as strings — converting them is covered in chapter 06.
- **Excel needs an engine.** If `read_excel` raises `ImportError: Missing optional dependency 'openpyxl'`, install it.

## Try it

1. Load `data.csv` and print the first 8 and last 3 rows.
2. Load `sales_data_sample.csv` — first without `encoding`, watch the error, then fix it with `latin1`.
3. Load `sample_Data.json` and print only the first 5 product names (`df["name"].head()`).
