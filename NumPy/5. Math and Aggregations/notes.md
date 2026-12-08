# 05 — Math and Aggregations

## Element-wise operations

Arithmetic between two same-shaped arrays happens **element by element** — position 0 with position 0, position 1 with position 1, and so on. No loop needed.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print(a + b)   # [11 22 33]
print(a - b)   # [ -9 -18 -27]
print(a * b)   # [10 40 90]      — element-wise, NOT matrix multiplication
print(a / b)   # [0.1 0.1 0.1]   — division always returns floats
```

For actual matrix multiplication use `a @ b` (or `np.dot`) — `*` never does that.

## Operations with a single number (scalar broadcasting)

A scalar is applied to **every element** — the simplest case of broadcasting:

```python
a = np.array([1, 2, 3])

print(a + 2)   # [3 4 5]
print(a - 5)   # [-4 -3 -2]
print(a * 3)   # [3 6 9]
print(a / 2)   # [0.5 1.  1.5]
print(a ** 2)  # [1 4 9]
```

## Comparison operations and boolean masking

Comparisons are also element-wise and return a **boolean array**:

```python
a = np.array([5, 10, 15, 20])

print(a > 10)        # [False False  True  True]
print(a[a > 10])     # [15 20]   — boolean mask used as a filter
```

`arr[condition]` — "keep the elements where the condition is True" — is the NumPy idiom for filtering. Chapter 06 goes deeper.

## Universal functions (ufuncs)

NumPy ships fast element-wise math functions:

```python
a = np.array([1, 4, 9, 16])

print(np.sqrt(a))   # [1. 2. 3. 4.]
print(np.log(a))    # [0.  1.38629436  2.19722458  2.77258872]  — natural log
print(np.exp(np.array([0, 1])))   # [1.  2.71828183]            — e ** x
```

Others in the same family: `np.abs`, `np.sin`, `np.cos`, `np.round`, `np.floor`, `np.ceil`, `np.log10`, `np.log2`.

## Aggregation functions

**Aggregation** reduces an array to a single value:

```python
a = np.array([1, 2, 3, 4])

print(np.sum(a))      # 10
print(np.mean(a))     # 2.5
print(np.min(a))      # 1
print(np.max(a))      # 4
print(np.std(a))      # 1.118033988749895   — standard deviation
print(np.var(a))      # 1.25                — variance (std squared)
print(np.median(a))   # 2.5
```

Most exist as methods too: `a.sum()`, `a.mean()`, `a.min()`, `a.max()`, `a.std()`. (`np.median` is function-only.) Related: `np.argmin` / `np.argmax` return the *index* of the min/max rather than the value.

## The axis argument

On a 2D array, aggregations can collapse just one dimension. The rule: **`axis=N` is the axis that disappears.**

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])          # shape (2, 3)

print(m.sum())          # 21        — everything
print(m.sum(axis=0))    # [5 7 9]   — collapse rows: one result per COLUMN
print(m.sum(axis=1))    # [ 6 15]   — collapse columns: one result per ROW
```

| Call | Collapses | Result shape | Read it as |
|---|---|---|---|
| `m.sum()` | everything | scalar | grand total |
| `m.sum(axis=0)` | axis 0 (rows) | `(3,)` | column totals |
| `m.sum(axis=1)` | axis 1 (columns) | `(2,)` | row totals |

The same `axis=` works for `mean`, `min`, `max`, `std`, and friends.

## Broadcasting

Broadcasting now has its own chapter — see 9. Broadcasting.

## Common pitfalls

- **`*` is not matrix multiplication.** Element-wise: `*`. Matrix product: `@`.
- **`np.log(0)` gives `-inf` and `np.sqrt(-1)` gives `nan`** — each with a RuntimeWarning, not an exception. Check your data range first.
- **Axis direction trips everyone.** Remember: the axis you pass is the one that *goes away*. `axis=0` on a (2, 3) array leaves shape (3,).
- **Chained comparisons don't work.** `1 < a < 4` raises an error on arrays — use `(a > 1) & (a < 4)` with parentheses (see chapter 06).
- **Integer arrays can overflow** during `sum`/`prod` on huge inputs with small dtypes; pass `dtype=np.int64` to the aggregation if in doubt.

---
