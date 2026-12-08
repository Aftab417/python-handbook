# 09 — Broadcasting

**Broadcasting** is how NumPy performs math between arrays of *different* shapes: the smaller array is virtually stretched (no copy is made) to match the larger one. It is the reason you almost never need a loop in NumPy.

## The two rules

NumPy compares the two shapes **right to left**, one dimension at a time:

1. **If one array has fewer dimensions**, its shape is padded with `1`s on the *left*. A `(3,)` array meeting a `(2, 3)` array is treated as `(1, 3)`.
2. **Two dimensions are compatible** when they are **equal**, or **one of them is 1** — the 1 stretches to match the other. Any other combination raises a `ValueError`.

If every dimension pair is compatible, the result takes the larger size in each position.

## Scalar broadcasting

A single number stretches over every element — the simplest case:

```python
import numpy as np

a = np.array([1, 2, 3])
print(a * 10)    # [10 20 30]
print(a + 100)   # [101 102 103]
```

Shape-wise: `(3,)` vs scalar — the scalar acts like shape `(1,)` and stretches.

## 1D over 2D: broadcasting a row

A `(3,)` array meeting a `(2, 3)` array becomes `(1, 3)` and is applied to **each row**:

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])          # shape (2, 3)
row = np.array([10, 20, 30])       # shape (3,) -> (1, 3)

print(a + row)
# [[11 22 33]
#  [14 25 36]]
```

## Broadcasting a column

A `(2, 1)` column stretches **across the columns**:

```python
col = np.array([[100],
                [200]])            # shape (2, 1)

print(a + col)
# [[101 102 103]
#  [204 205 206]]
```

Both sides can stretch at once — `(3, 1)` + `(1, 4)` gives a full `(3, 4)` grid:

```python
col = np.array([[0], [10], [20]])   # (3, 1)
row = np.array([1, 2, 3, 4])        # (4,) -> (1, 4)
print((col + row).shape)            # (3, 4)
```

## Shape-compatibility table

| A shape | B shape | Result | Why |
|---|---|---|---|
| `(3,)` | scalar | `(3,)` | scalar stretches over everything |
| `(2, 3)` | `(3,)` | `(2, 3)` | `(3,)` padded to `(1, 3)`, the 1 stretches |
| `(2, 3)` | `(2, 1)` | `(2, 3)` | the 1 stretches across columns |
| `(3, 1)` | `(1, 4)` | `(3, 4)` | both 1s stretch |
| `(2, 3)` | `(2,)` | **ValueError** | right-to-left: 3 vs 2 — unequal, neither is 1 |

## The common ValueError

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])    # shape (2, 3)
b = np.array([10, 20])       # shape (2,)

# a + b
# ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```

It *feels* like `b` should match "one value per row", but rule 1 pads on the **left**: `(2,)` becomes `(1, 2)`, and 3 vs 2 fails. The fix is to make `b` an explicit column:

```python
print(a + b.reshape(2, 1))   # or b[:, np.newaxis]
# [[11 12 13]
#  [24 25 26]]
```

## Real use cases

**Normalizing columns** (standardizing features) — `X` is `(3, 2)`, the per-column mean and std are `(2,)`, broadcasting lines them up with every row:

```python
X = np.array([[1.0, 10.0],
              [2.0, 20.0],
              [3.0, 30.0]])

X_norm = (X - X.mean(axis=0)) / X.std(axis=0)
print(X_norm)
# [[-1.22474487 -1.22474487]
#  [ 0.          0.        ]
#  [ 1.22474487  1.22474487]]
```

**Adding a bias vector** — a layer output of shape `(batch, features)` plus a bias of shape `(features,)`:

```python
outputs = np.array([[0.5, 1.5, 2.5],
                    [1.0, 2.0, 3.0]])   # (2, 3)
bias = np.array([0.1, 0.2, 0.3])        # (3,)
print(outputs + bias)
# [[0.6 1.7 2.8]
#  [1.1 2.2 3.3]]
```

Same pattern everywhere: unit conversion (`prices_usd * rate`), centering data (`X - X.mean(axis=0)`), distance grids (`(3, 1)` vs `(1, 4)`).

## Common pitfalls

- **Padding happens on the left, never the right.** `(2,)` against `(2, 3)` does *not* mean "one per row" — it becomes `(1, 2)` and fails. Reshape to `(2, 1)` when you mean a column.
- **`(3,)` and `(3, 1)` behave completely differently.** The first is a row-ish 1D array; the second is a true column. `arr[:, 0]` vs `arr[:, 0:1]` (chapter 06) is exactly this distinction.
- **Broadcasting never copies data**, so it is free memory-wise — but the *result* is a full new array. `(1000, 1)` + `(1, 1000)` allocates a million elements.
- **Silent success can be worse than the error.** If shapes happen to be compatible in a way you did not intend (say `(3, 3)` + `(3,)`), you get a wrong answer, not a crash. Print `.shape` when results look off.

---
