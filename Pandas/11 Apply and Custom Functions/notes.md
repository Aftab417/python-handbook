# 11 — apply, map and Custom Functions

Sometimes no built-in method does what you need, and you want to run **your own function** over the data. Pandas offers a small family of tools for that — and one big rule: reach for them *last*, because vectorized operations are faster and clearer. The examples use:

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name": ["Ali", "Ahmad", "Taha", "Haider", "Ubaid"],
    "age": [20, 22, 34, 19, 16],
    "salaries": [40000, 50000, 35000, 60000, 58000],
    "city": ["Lahore", "Karachi", "Islamabad", "Multan", "Lahore"],
})
```

## The family at a glance

| Tool | Works on | Function receives | Typical job |
|---|---|---|---|
| `Series.map` | one column | one **value** (or dict lookup) | recode values via a mapping |
| `Series.apply` | one column | one **value** | custom per-value logic, extra args |
| `DataFrame.apply(axis=0)` | whole table | one **column** (Series) | per-column summaries |
| `DataFrame.apply(axis=1)` | whole table | one **row** (Series) | combine several columns per row |
| `DataFrame.map` | whole table | one **cell** | elementwise formatting/cleaning |

## `Series.map` — value-by-value lookup

With a **dict**, `map` is a lookup table — every value is replaced by its entry, and values missing from the dict become `NaN`:

```python
province = {"Lahore": "Punjab", "Multan": "Punjab", "Karachi": "Sindh"}
df["province"] = df["city"].map(province)   # Islamabad -> NaN
```

With a **function**, it calls the function on each value:

```python
df["name"].map(len)                      # length of each name
df["salaries"].map(lambda s: s / 1000)
```

## `Series.apply` — per-value with extra arguments

Nearly identical to `map`-with-a-function, but `apply` can forward extra arguments to your function:

```python
def grade(salary, cutoff):
    return "high" if salary >= cutoff else "low"

df["band"] = df["salaries"].apply(grade, cutoff=50000)
```

For simple per-value functions, `map` and `apply` are interchangeable — pick one and be consistent.

## `DataFrame.apply` — whole columns or whole rows

On a DataFrame, the function no longer receives single values — it receives an entire **column** or **row** as a Series, controlled by `axis`:

```python
# axis=0 (default): one COLUMN at a time
df[["age", "salaries"]].apply(lambda col: col.max() - col.min())

# axis=1: one ROW at a time — combine several columns
def describe_row(row):
    return f"{row['name']} ({row['age']}) earns {row['salaries']}"

df["summary"] = df.apply(describe_row, axis=1)
```

`axis=1` is the one you will actually reach for: "compute something from several columns of each row". It is also the slowest tool in the family — one Python call *per row*.

## `DataFrame.map` — every cell

Elementwise over the whole table (pandas 2.1+; in older code you will see the same thing spelled `applymap`):

```python
df[["name", "city"]].map(str.upper)
```

Use it only on a homogeneous block of cells — mixing types (numbers and strings) makes the function's job messy.

## Vectorized alternatives — `.str` and `.dt`

Most "loop over the strings/dates" jobs already exist as **accessors**, implemented in fast compiled code:

```python
df["name"].str.upper()      # not: df["name"].apply(str.upper)
df["name"].str.len()        # not: df["name"].map(len)
df["city"].str.contains("a")

dates = pd.to_datetime(pd.Series(["2024-01-15", "2024-06-30"]))
dates.dt.month_name()       # not: dates.apply(lambda d: d.month_name())
```

If a `.str`/`.dt` method exists for your task, it beats `apply` on speed *and* readability.

## When NOT to use apply — vectorization first

`apply` runs a Python function once per element or row; vectorized operations process the whole column in one compiled pass. On large data the difference is orders of magnitude.

```python
# Bad — Python loop in disguise:
df["raise"] = df["salaries"].apply(lambda s: s * 1.10)
# Good — one vectorized operation:
df["raise"] = df["salaries"] * 1.10

# Bad:
df["band"] = df["salaries"].apply(lambda s: "high" if s >= 50000 else "low")
# Good — vectorized condition:
df["band"] = np.where(df["salaries"] >= 50000, "high", "low")
```

**The decision ladder** — try each step before falling to the next:

1. Built-in method or plain arithmetic (`+`, `*`, `.sum()`, `.abs()`, ...)
2. `.str` / `.dt` accessor
3. `np.where` / `np.select` or boolean-mask assignment (`df.loc[mask, col] = ...`)
4. Only then `map` / `apply` — logic too custom for the above

`apply` is not "wrong" — it is the flexible, slow fallback. On a 5-row teaching table nobody cares; on 5 million rows, step 1 vs step 4 is seconds vs minutes.

## Common pitfalls

- **`map` with an incomplete dict silently produces `NaN`** for unmapped values. If you want "leave the rest unchanged", use `df["city"].replace(mapping)` instead.
- **Confusing the two `map`s.** `Series.map` is per value; `DataFrame.map` is per cell over the whole table. `DataFrame.apply` is per column/row — never per cell.
- **Forgetting `axis=1`.** `df.apply(f)` hands your function *columns*; a row-wise function then fails with a `KeyError` on a column name it expected as a row field.
- **Using `apply` for arithmetic.** `col.apply(lambda x: x * 2)` is a slow spelling of `col * 2`.
- **Old tutorials use `applymap`** — deprecated since pandas 2.1; the modern name is `DataFrame.map`.
- **Row-wise `apply` on big data.** If it feels slow, it is — revisit the decision ladder; `np.select` handles surprisingly complex multi-condition logic.

## Try it

1. Map `city` to a `province` column with a dict; fix the `NaN` for Islamabad using `fillna` (or extend the dict).
2. Write `tax(salary, rate)` returning the tax amount and add a `tax` column with `apply(..., rate=0.05)`.
3. Rebuild the `band` column three ways — `apply` with a lambda, `np.where`, and `df.loc` mask assignment — and confirm all three agree.
4. Load `sales_data_sample.csv` (`encoding="latin1"`) and create a `DEALSIZE_rank` column mapping Small/Medium/Large to 1/2/3. Which tool from the table fits best, and why?
