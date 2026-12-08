# 02 — Creating Arrays

## From lists and tuples

`np.array()` converts any (nested) sequence into an ndarray.

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])          # from list
arr2 = np.array((1, 2, 3, 4, 5))         # from tuple

arr_2d = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8]])        # nested list -> 2D array
print(arr_2d)
# [[1 2 3 4]
#  [5 6 7 8]]
print(arr_2d.shape)                      # (2, 4) — 2 rows, 4 columns
```

For 2D, every inner list must have the **same length** — otherwise NumPy cannot form a rectangle and raises an error (older versions created a dtype=object array, which is almost never what you want).

## Prefilled arrays: zeros, ones, full

These take a **shape** — a single int for 1D, a tuple for 2D and up.

```python
np.zeros(5)          # [0. 0. 0. 0. 0.]        — note: floats by default
np.zeros((2, 3))     # [[0. 0. 0.]
                     #  [0. 0. 0.]]

np.ones(4)           # [1. 1. 1. 1.]
np.ones((3, 2))      # 3x2 array of 1.

np.full(3, 5)        # [5 5 5]                 — every element is 5
np.full((3, 3), 5)   # 3x3 array of 5
```

`zeros` is the standard way to pre-allocate a result array; `ones` is handy for building constant terms; `full` covers any other fill value.

## Ranges: arange and linspace

```python
np.arange(2, 10)       # [2 3 4 5 6 7 8 9]   — like range(): stop is EXCLUDED
np.arange(1, 9, 2)     # [1 3 5 7]           — start, stop, step

np.linspace(0, 10, 5)  # [ 0.   2.5  5.   7.5 10. ]
```

The difference is what you specify:

| Function | You give | Endpoint | Best for |
|---|---|---|---|
| `arange(start, stop, step)` | the **step** | excluded | integer sequences |
| `linspace(start, stop, num)` | the **count** | included | evenly spaced floats (plot axes, sampling) |

## Identity matrix: eye

```python
np.eye(3)
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
```

`np.eye(n)` builds the n x n **identity matrix** — ones on the diagonal, zeros elsewhere. Multiplying any matrix by it leaves the matrix unchanged (the matrix version of "times 1").

## Choosing the dtype

Every creation function accepts a `dtype=` argument. Common dtypes: `int32`, `int64`, `float32`, `float64` (default for floats), `bool`.

```python
np.zeros(3, dtype=int)              # [0 0 0]        — ints, not 0.
np.array([1, 2, 3], dtype=float)    # [1. 2. 3.]
np.arange(5, dtype='float32')       # [0. 1. 2. 3. 4.]  — half the memory of float64
```

If you don't specify, NumPy infers: all-int input gives an integer dtype, any float present gives `float64`, and `zeros`/`ones`/`linspace` default to `float64`.

## Quick reference

| Function | Creates |
|---|---|
| `np.array(seq)` | array from list/tuple (nested for 2D+) |
| `np.zeros(shape)` | all 0. |
| `np.ones(shape)` | all 1. |
| `np.full(shape, v)` | all `v` |
| `np.arange(a, b, step)` | range of values, stop excluded |
| `np.linspace(a, b, n)` | `n` evenly spaced values, stop included |
| `np.eye(n)` | n x n identity matrix |

## Common pitfalls

- **Shape is a tuple.** `np.zeros(2, 3)` is a `TypeError` — write `np.zeros((2, 3))`. (The second positional argument of `zeros` is `dtype`, not another dimension.)
- **`arange` with float steps accumulates rounding error**, and the endpoint may or may not appear. For floats, prefer `linspace`.
- **`zeros`/`ones` return floats** — pass `dtype=int` if you need integers, or comparisons and indexing code downstream may surprise you.
- **Ragged nested lists don't make a 2D array.** `[[1, 2], [3]]` cannot become a rectangle.

---
