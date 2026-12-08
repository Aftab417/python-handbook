# 05 — Selecting and Filtering Data

Most day-to-day pandas work is carving the table down to the part you care about: **selecting** columns and rows, and **filtering** rows by conditions. The examples use this DataFrame:

```python
import pandas as pd

data = {
    "name": ["Ali", "Ahmad", "Taha", "Haider", "Ubaid", "Zakria", "Kashif", "Shahzaib"],
    "age": [20, 22, 34, 19, 16, 28, 35, 17],
    "salaries": [40000, 50000, 35000, 60000, 58000, 38000, 43000, 80000],
}

df = pd.DataFrame(data)
```

## Selecting columns

### Single column — single brackets, returns a Series

```python
column = df["name"]
print(column)          # a Series
```

### Multiple columns — double brackets, returns a DataFrame

The inner brackets are a Python *list* of column names; the outer brackets do the selecting:

```python
subset = df[["name", "age"]]
print(subset)          # a DataFrame with two columns

print(df[["name", "salaries"]])
```

| Syntax | Returns |
|---|---|
| `df["name"]` | Series |
| `df[["name"]]` | DataFrame with one column |
| `df[["name", "age"]]` | DataFrame with two columns |

## `loc` vs `iloc`

Two indexers, one crucial difference:

- **`loc`** selects by **label** (index names and column names).
- **`iloc`** selects by **integer position** (0-based, like list indexing).

```python
df2 = df.set_index("name")

print(df2.loc["Taha"])              # row by label
print(df2.loc["Taha", "age"])       # single cell: row label, column label
print(df2.loc[["Ali", "Ahmad"], ["age"]])   # sub-table by labels

print(df2.iloc[0])                  # first row, whatever its label
print(df2.iloc[0, 1])               # row 0, column 1
print(df2.iloc[0:3])                # first three rows
```

Slicing behaves differently too: `iloc[0:3]` **excludes** the end (Python style), while `loc["Ali":"Taha"]` **includes** both endpoints (label style).

With the default 0, 1, 2, ... index, `loc[0]` and `iloc[0]` happen to agree — but after sorting or filtering, labels and positions drift apart, and confusing the two is a classic bug.

## Filtering with boolean conditions

A comparison on a column produces a Series of `True`/`False` — a **boolean mask**. Putting the mask inside `df[...]` keeps only the `True` rows:

```python
# Employees with high salaries
high_salary = df[df["salaries"] > 50000]
print(high_salary)

# Employees with low salaries
low_salary = df[df["salaries"] < 40000]

# Older / younger employees
older_emp = df[df["age"] > 20]
younger_emp = df[df["age"] < 20]
```

### Multiple conditions

Combine masks with `&` (and), `|` (or), `~` (not) — and **parenthesize every condition**:

```python
# age > 20 AND salary < 50000
j_employ = df[(df["age"] > 20) & (df["salaries"] < 50000)]

# age < 20 AND salary > 50000
s_employ = df[(df["age"] < 20) & (df["salaries"] > 50000)]

# age < 18 OR salary > 60000
either = df[(df["age"] < 18) | (df["salaries"] > 60000)]

# NOT (age > 20)
not_older = df[~(df["age"] > 20)]
```

## `isin` — membership tests

Instead of chaining many `|` conditions, test against a list:

```python
picked = df[df["name"].isin(["Ali", "Taha", "Kashif"])]
not_picked = df[~df["name"].isin(["Ali", "Taha", "Kashif"])]
```

## `between` — range tests

`between` is inclusive on both ends by default:

```python
twenties = df[df["age"].between(20, 29)]
mid_salary = df[df["salaries"].between(40000, 60000)]
```

## String filters — the `.str` accessor

Text columns get string methods through `.str`, each returning a boolean mask:

```python
a_names = df[df["name"].str.startswith("A")]
has_ha = df[df["name"].str.contains("ha")]
has_ha_any_case = df[df["name"].str.contains("HA", case=False)]
ends_b = df[df["name"].str.endswith("b")]
```

`str.contains` treats its pattern as a regular expression by default; for a literal search of special characters pass `regex=False`.

## Common pitfalls

- **`and` / `or` / `not` do not work on masks.** They raise `ValueError: The truth value of a Series is ambiguous`. Use `&`, `|`, `~`.
- **Missing parentheses break precedence.** `df[df["age"] > 20 & df["salaries"] < 50000]` fails because `&` binds tighter than `>`. Always write `(cond1) & (cond2)`.
- **Chained indexing for assignment.** `df[df["age"] > 20]["salaries"] = 0` may modify a copy and warns. Assign through one `loc`: `df.loc[df["age"] > 20, "salaries"] = 0`.
- **`df["name", "age"]` is a `KeyError`** — multiple columns need the inner list: `df[["name", "age"]]`.
- **`str.contains` on a column with missing values** returns `NaN` entries that break the mask — pass `na=False`.
- **Filtering keeps the original index labels** (you might see 2, 5, 7). That is normal; use `.reset_index(drop=True)` if you want 0, 1, 2 again.

## Try it

1. Select `name` and `salaries` for employees older than 25.
2. Find employees aged 18-30 (inclusive) earning over 45000, using `between` and `&`.
3. Find all employees whose name contains the letter "a" in either case, and count them.
