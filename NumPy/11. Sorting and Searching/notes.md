# 11 — Sorting and Searching

This chapter covers ordering arrays and asking "where is ...?" questions — the building blocks of ranking, filtering and lookups.

## np.sort vs arr.sort()

Two spellings with very different behavior:

- **`np.sort(a)`** returns a **sorted copy** — the original stays as it was.
- **`a.sort()`** sorts **in place** — and returns `None`.

```python
import numpy as np

a = np.array([30, 10, 50, 20, 40])

print(np.sort(a))   # [10 20 30 40 50]
print(a)            # [30 10 50 20 40]   — untouched

a.sort()            # in place
print(a)            # [10 20 30 40 50]
```

Descending order has no flag — reverse the sorted result: `np.sort(a)[::-1]`.

## Sorting along an axis

On 2D arrays the default is `axis=-1` (the last axis), i.e. **each row is sorted independently**. `axis=0` sorts down each column:

```python
m = np.array([[3, 1, 2],
              [9, 7, 8]])

print(np.sort(m))           # axis=1 — inside each row
# [[1 2 3]
#  [7 8 9]]

m2 = np.array([[9, 1],
               [3, 7]])
print(np.sort(m2, axis=0))  # down each column
# [[3 1]
#  [9 7]]
```

Note that axis sorting treats every row (or column) separately — rows are **not** kept together as records. To sort whole rows by one column, use `argsort`.

## argsort — the indexes that would sort

**`np.argsort(a)`** returns the *order of indexes*, not the values. Its superpower: sorting one array **by another**.

```python
a = np.array([30, 10, 20])
order = np.argsort(a)
print(order)      # [1 2 0]   — smallest is a[1], then a[2], then a[0]
print(a[order])   # [10 20 30]

names  = np.array(["ali", "sara", "omar"])
scores = np.array([70, 95, 85])
print(names[np.argsort(scores)[::-1]])   # ['sara' 'omar' 'ali'] — ranked by score
```

The same trick sorts a matrix's rows by one column: `m[m[:, 0].argsort()]`.

## np.where

Two forms — both essential:

```python
a = np.array([5, 10, 15, 20])

# Form 1: WHERE is the condition True? -> tuple of index arrays
print(np.where(a > 10))          # (array([2, 3]),)

# Form 2: element-wise if/else -> np.where(condition, if_true, if_false)
print(np.where(a > 10, 1, 0))    # [0 0 1 1]
print(np.where(a > 10, a, 0))    # [ 0  0 15 20]
```

Form 2 is a vectorized `if/else` over the whole array — replacing outliers, clipping, labeling — with no loop.

## argmax / argmin

The **index** of the extreme value (`np.max`/`np.min` give the value itself):

```python
a = np.array([5, 30, 15, 20])
print(np.argmax(a))     # 1
print(np.argmin(a))     # 0
print(a[np.argmax(a)])  # 30
```

With ties, the **first** occurrence wins. In ML, `argmax` is how a row of class probabilities becomes a predicted label.

## searchsorted

For a **sorted** array: the index where a value would be inserted to keep it sorted — a fast binary search:

```python
a = np.array([1, 3, 5, 7])
print(np.searchsorted(a, 4))           # 2
print(np.searchsorted(a, [0, 5, 8]))   # [0 2 4]
```

On an unsorted array it silently returns garbage — sort first.

## unique

Sorted distinct values, optionally with counts:

```python
a = np.array([3, 1, 2, 3, 1])
print(np.unique(a))    # [1 2 3]

values, counts = np.unique(a, return_counts=True)
print(values)          # [1 2 3]
print(counts)          # [2 1 2]
```

`return_counts=True` is a one-line frequency table — the NumPy version of `Counter`.

## any / all

Reduce a boolean array to a single answer:

```python
a = np.array([5, 10, 15, 20])
print(np.any(a > 15))   # True   — at least one passes
print(np.all(a > 15))   # False  — not every one passes
```

Both accept `axis=` like other aggregations: `(m > 0).all(axis=1)` asks "is every value in each row positive?".

## Cheat sheet

| Question | Tool |
|---|---|
| Sorted copy / sort in place | `np.sort(a)` / `a.sort()` |
| Sort rows or columns of 2D | `np.sort(m, axis=...)` |
| Order that would sort | `np.argsort(a)` |
| Where is the condition True? | `np.where(cond)` |
| Vectorized if/else | `np.where(cond, x, y)` |
| Position of max / min | `np.argmax` / `np.argmin` |
| Insert position in sorted array | `np.searchsorted` |
| Distinct values (+ counts) | `np.unique(..., return_counts=True)` |
| At least one / every element True | `np.any` / `np.all` |

## Common pitfalls

- **`a.sort()` returns `None`.** Writing `a = a.sort()` destroys your array. In-place method or `np.sort` copy — pick one deliberately.
- **Axis sorting breaks up rows.** `np.sort(m, axis=0)` sorts each column *independently*; records are scrambled. Use `argsort` on the key column to reorder whole rows.
- **`np.where(cond)` returns a tuple**, even in 1D — grab the array with `np.where(cond)[0]` when you want plain indexes.
- **`searchsorted` requires sorted input** and never checks. Unsorted data gives wrong answers, not errors.
- **`if arr:` raises** "truth value is ambiguous" — say what you mean with `arr.any()` or `arr.all()`.

---
