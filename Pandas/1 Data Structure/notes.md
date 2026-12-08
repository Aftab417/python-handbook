# 01 — Series and DataFrames

## The two core structures

Everything in pandas is built on two objects:

- **Series** — a one-dimensional labeled array. Like a single column in a table.
- **DataFrame** — a two-dimensional table of rows and columns. Like a spreadsheet, or a dict of Series that share one row index.

| | Series | DataFrame |
|---|---|---|
| Dimensions | 1 (values + index) | 2 (rows + columns) |
| Think of it as | one column | whole table |
| Create from | list, dict, scalar | dict of lists, list of dicts, another DataFrame |
| Selecting one column of a DataFrame gives | — | a Series |

## Creating a Series

A Series holds data of any single type (integers, floats, strings, even mixed — see the pitfall below).

```python
import pandas as pd

a = [1, 2, 7, 9]
myvar = pd.Series(a)
print(myvar)
```

```text
0    1
1    2
2    7
3    9
dtype: int64
```

The left column is the **index** (the labels), the right column is the values, and `dtype` tells you the data type of the values.

## Labels (the index)

If you specify nothing else, values are labeled with their position: the first value has index `0`, the second has index `1`, and so on. You can use the label to access a specific value:

```python
c = pd.Series(["ali", "ahmad", "taha", "ubaid", "zakria"])
print(c[0])   # 'ali'
print(c[3])   # 'ubaid'
```

### Creating your own labels

With the **`index`** argument you can name the labels yourself, then access values by those names:

```python
c = ["ali", "ahmad", "taha", "ubaid", "zakria"]
myvar = pd.Series(c, index=["a", "b", "x", "y", "z"])
print(myvar)
print(myvar["x"])   # 'taha'
```

## Key/value data as a Series

A dictionary converts directly into a Series — the **keys become the index** and the values become the data:

```python
calories = {"Day1": 420, "Day2": 320, "Day3": 220}
myvar = pd.Series(calories)
print(myvar)
```

To keep only some of the items, pass `index` with the keys you want:

```python
myvar = pd.Series(calories, index=["Day1", "Day2"])   # only Day1 and Day2
```

## Creating a DataFrame

A **DataFrame** is a two-dimensional structure — a table with rows and columns. The most common way to build one by hand is from a dict of lists: each key becomes a **column name**, each list becomes that column's values.

```python
data = {
    "Duration": [20, 40, 70],
    "Calories": [420, 220, 150],
}

df = pd.DataFrame(data)
print(df)
```

```text
   Duration  Calories
0        20       420
1        40       220
2        70       150
```

All the lists must have the same length — every column needs a value for every row.

## Locating rows with `loc`

`loc` selects rows by their **index label**:

```python
print(df.loc[0])         # one row  -> returned as a Series
print(df.loc[[0, 1]])    # list of rows -> returned as a DataFrame
```

Note the difference: `df.loc[0]` (single label) returns a **Series**, while `df.loc[[0, 1]]` (list of labels, double brackets) returns a **DataFrame**. This single/double-bracket pattern comes back everywhere in pandas.

## Named indexes

With the `index` argument you can give rows your own labels instead of 0, 1, 2:

```python
df = pd.DataFrame(data, index=["Day1", "Day2", "Day3"])
print(df)
```

```text
      Duration  Calories
Day1        20       420
Day2        40       220
Day3        70       150
```

Then use the named index in `loc` to access rows:

```python
print(df.loc["Day1"])             # single row as a Series
print(df.loc[["Day1", "Day2"]])   # two rows as a DataFrame
```

## Common pitfalls

- **Mixed types silently become `object` dtype.** `pd.Series(["2", "aftab", 2, 6])` works, but the dtype is `object` (generic Python objects). Numeric methods like `.mean()` will fail or misbehave — keep each Series to one logical type.
- **`c[0]` on a plain list is Python indexing, not pandas.** In the rough notes, `pd.Series(c[0])` first indexes the *list* and then wraps one string in a Series. To index by label in pandas, build the Series first, then use `myvar["x"]` or `myvar.loc["x"]`.
- **Ragged dicts fail.** `pd.DataFrame({"a": [1, 2], "b": [1]})` raises `ValueError` — all columns must be equally long.
- **`loc` uses labels, not positions.** With a default index they look identical (both are 0, 1, 2). With named indexes, `df.loc["Day1"]` works but `df.loc[0]` raises `KeyError` — position-based access is `df.iloc[0]` (chapter 05).

## Try it

1. Build a Series of five city names with custom labels and access the third city by its label.
2. Build a DataFrame of three friends with columns `name`, `age`, `city`, indexed by nickname.
3. Print one row as a Series and two rows as a DataFrame, and compare the shapes of the output.
