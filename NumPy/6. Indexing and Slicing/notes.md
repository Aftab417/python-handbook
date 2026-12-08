# 06 — Indexing and Slicing

## Indexing in 1D arrays

Exactly like Python lists — zero-based, negatives count from the end:

```python
import numpy as np

a = np.array([10, 20, 30, 40, 50])
print(a[0])    # 10
print(a[2])    # 30
print(a[-1])   # 50   — last element
print(a[-2])   # 40
```

## Slicing in 1D arrays

The pattern is `a[start:stop:step]` — **stop is excluded**, and every part is optional:

```python
a = np.array([10, 20, 30, 40, 50])

print(a[1:4])    # [20 30 40]
print(a[:3])     # [10 20 30]       — from the beginning
print(a[2:])     # [30 40 50]       — to the end
print(a[::2])    # [10 30 50]       — every 2nd element
print(a[::-1])   # [50 40 30 20 10] — reversed
```

## Indexing in 2D arrays

The syntax is `arr[row, col]`. A `:` in a position means "everything along that axis".

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# full rows
print(arr[0])       # [1 2 3]
print(arr[2])       # [7 8 9]

# full columns — use ':' for "all rows"
print(arr[:, 0])    # [1 4 7]   — first column
print(arr[:, 2])    # [3 6 9]   — third column

# single elements: arr[row, col]
print(arr[0, 0])    # 1
print(arr[1, 2])    # 6
print(arr[2, 1])    # 8
```

`arr[1, 2]` and `arr[1][2]` give the same element, but `arr[1, 2]` is the proper form — one indexing operation instead of two, and it extends to slices.

## Slicing in 2D arrays

Slice each axis independently: `arr[row_slice, col_slice]`.

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(arr[0:2, 0:2])   # top-left 2x2 sub-matrix
# [[1 2]
#  [4 5]]

print(arr[:, 1:3])     # all rows, columns 1-2
# [[2 3]
#  [5 6]
#  [8 9]]

print(arr[1:3, :])     # rows 1-2, all columns
# [[4 5 6]
#  [7 8 9]]
```

## Fancy indexing

Pass a **list of indexes** to pick arbitrary elements, in any order, with repeats allowed:

```python
a = np.array([10, 20, 30, 40, 50])
print(a[[0, 2, 4]])    # [10 30 50]
print(a[[4, 0, 0]])    # [50 10 10]

m = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(m[[0, 2]])           # rows 0 and 2
print(m[[0, 2], [1, 2]])   # elements (0,1) and (2,2) -> [2 9]
```

## Boolean masking

Filter with a condition — the workhorse of data cleaning:

```python
a = np.array([10, 20, 30, 40, 50])

mask = a > 25
print(mask)          # [False False  True  True  True]
print(a[mask])       # [30 40 50]
print(a[a > 25])     # [30 40 50]   — same thing, inline
```

Combine conditions with `&` (and), `|` (or), `~` (not) — **parentheses required**, and never use Python's `and`/`or` on arrays:

```python
print(a[(a > 15) & (a < 45)])   # [20 30 40]
print(a[(a < 15) | (a > 45)])   # [10 50]
```

Masks also assign: `a[a > 25] = 0` zeroes out every element over 25.

## Views vs copies

The behavior that surprises everyone coming from lists:

- **Slicing returns a view** — a window onto the *same* data. Modifying the slice modifies the original.
- **Fancy indexing and boolean masking return copies** — independent arrays.

```python
a = np.array([10, 20, 30, 40, 50])

s = a[1:4]          # view
s[0] = 999
print(a)            # [ 10 999  30  40  50]   — original changed!

f = a[[0, 1]]       # fancy indexing -> copy
f[0] = -1
print(a[0])         # 10                      — original untouched
```

Need an independent slice? Copy explicitly: `s = a[1:4].copy()`.

## Cheat sheet

| Pattern | Meaning |
|---|---|
| `a[i]` | single element (1D) |
| `a[start:stop:step]` | slice (stop excluded) — **view** |
| `arr[r, c]` | single element (2D) |
| `arr[r_slice, c_slice]` | sub-matrix — **view** |
| `arr[:, c]` | full column |
| `arr[r, :]` or `arr[r]` | full row |
| `a[[i, j, k]]` | fancy indexing — **copy** |
| `a[cond]` | boolean mask — **copy** |

## Common pitfalls

- **Slices are views.** Mutating a slice mutates the source. Use `.copy()` when independence matters.
- **`and` / `or` on arrays raises** "truth value is ambiguous". Use `&` / `|`, and wrap each condition in parentheses — `&` binds tighter than `>`.
- **Stop is excluded** in every slice, same as core Python.
- **`arr[:, 0]` vs `arr[:, 0:1]`.** The first returns shape `(3,)` (1D); the second keeps 2D shape `(3, 1)`. Downstream broadcasting behaves differently for each.

---
