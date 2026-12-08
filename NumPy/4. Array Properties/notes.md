# 04 — Array Properties

## The core attributes

Every ndarray carries metadata describing its layout. These are **attributes, not methods** — no parentheses.

```python
import numpy as np

arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 11]])

print(arr.shape)   # (2, 5)  — 2 rows, 5 columns
print(arr.size)    # 10      — total number of elements
print(arr.ndim)    # 2       — number of dimensions
print(arr.dtype)   # int64   — data type of every element (int32 on Windows)
```

- **`shape`** — a tuple with the length of each dimension. Reading shapes fluently is the core skill of debugging NumPy code.
- **`size`** — total element count; always the product of the shape (`2 * 5 = 10`).
- **`ndim`** — how many dimensions: 1 for a vector, 2 for a matrix; equals `len(arr.shape)`.
- **`dtype`** — the single type shared by all elements.

For a 1D array the shape is a one-element tuple:

```python
v = np.array([1, 2, 3])
print(v.shape)   # (3,)   — NOT (3, 1) and not just 3
print(v.ndim)    # 1
```

## dtype and automatic upcasting

One float in the input is enough to make the **whole array** float — NumPy always picks the smallest type that can hold everything:

```python
arr = np.array([[1, 2, 3, 4.5, 5],
                [6, 7, 8, 9, 11]])
print(arr.dtype)   # float64  — the single 4.5 upcast everything
```

## astype — converting the dtype

`astype()` returns a **new array** with the requested type. The original is untouched.

```python
arr = np.array([[1, 2, 3, 4.5, 5],
                [6, 7, 8, 9, 11]])
print(arr.dtype)          # float64

arr_int = arr.astype(int)
print(arr_int.dtype)      # int64 (int32 on Windows)
print(arr_int)
# [[ 1  2  3  4  5]
#  [ 6  7  8  9 11]]      — 4.5 became 4
```

Float-to-int conversion **truncates toward zero** — `4.5` becomes `4`, `-4.5` becomes `-4`. It does not round; use `np.round(arr).astype(int)` if you want rounding.

Other useful conversions:

```python
np.array([0, 1, 2]).astype(bool)      # [False  True  True]
np.array(["1", "2"]).astype(int)      # [1 2]  — parses numeric strings
big = np.ones(1000).astype('float32') # halve memory vs float64
```

## Memory attributes

```python
arr = np.array([[1, 2, 3], [4, 5, 6]], dtype='int64')
print(arr.itemsize)   # 8   — bytes per element
print(arr.nbytes)     # 48  — total bytes (size * itemsize)
```

Ten million float64 values is ~80 MB; the same data as a Python list of floats is several times larger. This is the "less memory" claim from chapter 01, made concrete.

## Quick reference

| Attribute / method | Meaning | Example result |
|---|---|---|
| `arr.shape` | length of each dimension | `(2, 5)` |
| `arr.size` | total elements | `10` |
| `arr.ndim` | number of dimensions | `2` |
| `arr.dtype` | element type | `int64` |
| `arr.astype(t)` | **new** array converted to type `t` | — |
| `arr.itemsize` | bytes per element | `8` |
| `arr.nbytes` | total bytes | `80` |

## Common pitfalls

- **`arr.shape()` is a TypeError.** `shape`, `size`, `ndim`, `dtype` are attributes — no parentheses. `astype()` *is* a method.
- **`astype` does not modify in place.** `arr.astype(int)` alone does nothing visible; assign the result: `arr = arr.astype(int)`.
- **Truncation, not rounding.** `astype(int)` chops the decimal part.
- **Integer overflow is silent-ish.** Converting large values into a too-small dtype (e.g. `astype('int8')` for 300) wraps around; modern NumPy warns, older versions did not.
- **Default int size differs by platform** — commonly `int32` on Windows, `int64` on Linux/macOS. Specify `dtype='int64'` explicitly if it matters.

---
