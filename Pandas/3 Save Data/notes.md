# 03 — Saving Data

Every `read_*` function from chapter 02 has a mirror-image **`to_*` method** on the DataFrame. Reading is a *function of pandas* (`pd.read_csv(...)`); writing is a *method of the DataFrame* (`df.to_csv(...)`).

| Read | Write | Notes |
|---|---|---|
| `pd.read_csv` | `df.to_csv("out.csv", index=False)` | plain text, universal |
| `pd.read_excel` | `df.to_excel("out.xlsx", index=False)` | needs `openpyxl` |
| `pd.read_json` | `df.to_json("out.json")` | shape controlled by `orient` |

## Saving to CSV — `to_csv()`

```python
import pandas as pd

data = {
    "name": ["Ali", "Ahmad", "Aftab"],
    "age": [20, 23, 18],
    "salaries": [200000, 500000, 5000000],
}

df = pd.DataFrame(data)
df.to_csv("Employ_record.csv", index=False)
```

**`index=False` matters.** Without it, pandas writes the row index (0, 1, 2, ...) as an extra first column. When you later `read_csv` that file, the index comes back as a useless column named `Unnamed: 0`. For plain data exports, `index=False` is almost always what you want.

Other useful parameters:

```python
df.to_csv("out.csv", index=False, sep=";")            # different delimiter
df.to_csv("out.csv", index=False, encoding="utf-8")   # explicit encoding
df.to_csv("out.csv", index=False, columns=["name", "age"])  # subset of columns
```

## Saving to Excel — `to_excel()`

```python
data = {
    "Name": ["Aftab", "Ali", "Ahmad"],
    "age": [18, 20, 21],
    "salaries": [50000, 60000, 40000],
}

df = pd.DataFrame(data)
df.to_excel("output.xlsx", index=False)
```

- Requires **openpyxl** (`pip install openpyxl`), same as reading.
- `index=False` has the same meaning as for CSV — skip it and Excel gets an extra unnamed index column.
- Name the sheet with `sheet_name`:

```python
df.to_excel("output.xlsx", index=False, sheet_name="Employees")
```

To write **multiple sheets** into one workbook, use an `ExcelWriter`:

```python
with pd.ExcelWriter("report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Employees", index=False)
    df.describe().to_excel(writer, sheet_name="Stats")
```

## Saving to JSON — `to_json()`

```python
data = {
    "Name": ["Aftab", "Ali", "Ahmad"],
    "City": ["Layyah", "Islamabad", "Lahore"],
    "age": [18, 19, 18],
}

df = pd.DataFrame(data)
df.to_json("output.json")
```

By default (`orient="columns"`) the output is a dict of columns, each mapping index to value:

```json
{"Name":{"0":"Aftab","1":"Ali","2":"Ahmad"},"City":{"0":"Layyah", ...}}
```

That round-trips fine through `pd.read_json`, but is awkward for other consumers. The **`orient`** parameter controls the shape — the most useful for sharing is `records` (a list of row objects, the same shape as `sample_Data.json`):

```python
df.to_json("output.json", orient="records", indent=4)
```

```json
[
    {"Name": "Aftab", "City": "Layyah", "age": 18},
    ...
]
```

Note there is no `index` parameter to think about with `orient="records"` — the index is simply not written.

## Round-trip check

A quick habit after saving: read the file back and confirm it matches.

```python
df.to_csv("Employ_record.csv", index=False)
check = pd.read_csv("Employ_record.csv")
print(check.head())
print(check.shape)
```

## Common pitfalls

- **Forgetting `index=False`** with `to_csv`/`to_excel` — the classic source of the `Unnamed: 0` ghost column on the next read.
- **`to_*` methods overwrite silently.** Writing to an existing filename replaces it with no warning.
- **`PermissionError` on Excel files** usually means the file is currently open in Excel — close it and rerun.
- **Files land in the current working directory**, not next to the script, unless you give a full path.
- **JSON loses dtypes.** Dates become numbers or strings depending on options; if a column must survive exactly, prefer CSV plus explicit parsing, or document the `orient` you used.

## Try it

1. Build a small DataFrame of three products (name, price, stock) and save it as CSV, Excel, and JSON.
2. Save the CSV once with `index=True` and once with `index=False`, read both back, and compare the columns.
3. Save the JSON with `orient="records", indent=4` and open the file in a text editor — compare it with the default output.
