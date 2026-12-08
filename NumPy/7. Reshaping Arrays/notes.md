# 07 — Reshaping Arrays

## reshape — change shape, keep data

`reshape(new_shape)` rearranges the same elements into a new shape. The total element count must stay identical (`2 * 3 = 6 = 3 * 2`).

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6])

print(a.reshape(2, 3))
# [[1 2 3]
#  [4 5 6]]

print(a.reshape(3, 2))
# [[1 2]
#  [3 4]
#  [5 6]]
```

Elements fill **row by row** (C order): the first row takes the first 3 values, then the next row, and so on. `a.reshape(2, 4)` would raise `ValueError: cannot reshape array of size 6 into shape (2,4)`.

## reshape with -1 — "figure it out for me"

`-1` in at most one position tells NumPy to compute that dimension from the total size:

```python
a = np.array([1, 2, 3, 4, 5, 6])

print(a.reshape(2, -1))    # -1 becomes 3 -> shape (2, 3)
print(a.reshape(-1, 2))    # -1 becomes 3 -> shape (3, 2)
print(a.reshape(-1))       # back to flat 1D — shape (6,)
```

Two idioms worth memorizing:

- `arr.reshape(-1)` — flatten anything to 1D.
- `arr.reshape(-1, 1)` — turn a 1D array into a **column vector** `(n, 1)`; scikit-learn asks for this constantly ("Reshape your data..." error).

## flatten — multi-D to 1D (copy)

```python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])

flat = arr.flatten()
print(flat)        # [1 2 3 4 5 6]

flat[0] = 99
print(arr[0, 0])   # 1   — original unchanged: flatten always COPIES
```

## ravel — multi-D to 1D (view when possible)

```python
rav = arr.ravel()
print(rav)         # [1 2 3 4 5 6]

rav[0] = 99
print(arr[0, 0])   # 99  — original changed: ravel returned a VIEW
```

| | `flatten()` | `ravel()` |
|---|---|---|
| Returns | always a copy | a view when memory layout allows, else a copy |
| Memory / speed | extra allocation | free when it's a view |
| Safe to mutate independently | yes | no — may write through to the original |

Use `ravel()` for speed when you only *read* the result; use `flatten()` (or `ravel().copy()`) when you will modify it.

## transpose — swap rows and columns

Transposing flips a matrix across its diagonal: rows become columns.

```python
arr = np.array([[1, 2, 3],
                [4, 5, 6]])      # shape (2, 3)

t = arr.transpose()
print(t)
# [[1 4]
#  [2 5]
#  [3 6]]
print(t.shape)    # (3, 2)

print(arr.T)      # shortcut — identical result
```

`arr.T` is a **view**, produced instantly without moving any data. Classic use: `X.T @ X` in linear regression, or fixing data loaded in the wrong orientation.

## Transpose and 1D arrays

```python
v = np.array([1, 2, 3])
print(v.T)          # [1 2 3]  — unchanged!
print(v.T.shape)    # (3,)
```

A 1D array has only one axis, so there is nothing to swap. To get a real column vector, add a dimension first:

```python
col = v.reshape(-1, 1)        # shape (3, 1)
# or equivalently:
col = v[:, np.newaxis]        # shape (3, 1)
```

## Common pitfalls

- **Sizes must match exactly.** 6 elements can become (2, 3) or (6,) or (1, 6) — never (2, 4).
- **Only one `-1` allowed** per reshape call.
- **`reshape` usually returns a view** — writing into the reshaped array can modify the original, same as slices in chapter 06.
- **`.T` on 1D does nothing.** Shape `(3,)` has no second axis; use `reshape(-1, 1)` when you truly need a column.
- **`reshape` never reorders your data** — it only re-wraps the same flat sequence. If the result "looks scrambled", the data was in a different order than you assumed, often a job for `transpose` instead.

---
