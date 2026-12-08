# 10 — Joining and Splitting Arrays

Two mirrored jobs: **joining** combines several arrays into one, **splitting** cuts one array into several. Every joining function returns a **new array** (a copy — the inputs are untouched).

## np.concatenate — join along an existing axis

The general-purpose tool. Pass a *list* of arrays plus the axis to join along:

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate([a, b]))      # [1 2 3 4 5 6]
print(np.concatenate([a, b, a]))   # [1 2 3 4 5 6 1 2 3]
```

In 2D the **axis** decides the direction — `axis=0` adds rows, `axis=1` adds columns:

```python
m1 = np.array([[1, 2],
               [3, 4]])
m2 = np.array([[5, 6],
               [7, 8]])

print(np.concatenate([m1, m2], axis=0))   # stacked: shape (4, 2)
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

print(np.concatenate([m1, m2], axis=1))   # side by side: shape (2, 4)
# [[1 2 5 6]
#  [3 4 7 8]]
```

All dimensions **except** the join axis must match — you cannot `axis=1`-join a `(2, 2)` with a `(3, 2)`.

## vstack / hstack / dstack — direction built in

Convenience wrappers that read like English:

| Function | Direction | Roughly | 1D behavior |
|---|---|---|---|
| `np.vstack` | vertical (rows) | `concatenate(axis=0)` | treats `(3,)` as a row -> `(2, 3)` |
| `np.hstack` | horizontal (columns) | `concatenate(axis=1)` | plain end-to-end join |
| `np.dstack` | depth (3rd axis) | `concatenate(axis=2)` | pairs elements -> `(1, 3, 2)` |

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.vstack([a, b]))
# [[1 2 3]
#  [4 5 6]]

print(np.hstack([a, b]))    # [1 2 3 4 5 6]
```

`vstack` is the handy one: it happily stacks 1D arrays into a 2D matrix, which plain `concatenate` will not do.

## np.stack — join along a NEW axis

`concatenate` joins along an axis that already exists; **`stack` creates one**. Stacking two `(3,)` arrays gives `(2, 3)`:

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

s = np.stack([a, b])            # default axis=0
print(s.shape)                  # (2, 3)

print(np.stack([a, b], axis=1)) # shape (3, 2) — element-wise pairing
# [[1 4]
#  [2 5]
#  [3 6]]
```

With `stack`, every input must have **exactly the same shape**. Typical use: collecting many same-sized samples (images, feature rows) into one batch array.

## np.split and np.array_split

`np.split(a, n)` cuts into `n` **equal** parts — and raises if the length does not divide evenly. `np.array_split` allows uneven cuts (the first chunks get the extras):

```python
a = np.arange(6)                 # [0 1 2 3 4 5]
print(np.split(a, 3))            # [array([0, 1]), array([2, 3]), array([4, 5])]

# np.split(a, 4)                 # ValueError: array split does not result in an equal division

b = np.arange(7)                 # 7 elements into 3 parts — only array_split can
print(np.array_split(b, 3))      # [array([0, 1, 2]), array([3, 4]), array([5, 6])]
```

Both can also take a **list of cut indexes** instead of a count: `np.split(a, [2, 5])` gives `a[:2]`, `a[2:5]`, `a[5:]`.

## vsplit / hsplit — 2D shortcuts

The mirror images of `vstack`/`hstack`:

```python
m = np.arange(16).reshape(4, 4)

top, bottom = np.vsplit(m, 2)   # cut into row blocks
print(top)
# [[0 1 2 3]
#  [4 5 6 7]]

left, right = np.hsplit(m, 2)   # cut into column blocks
print(left)
# [[ 0  1]
#  [ 4  5]
#  [ 8  9]
#  [12 13]]
```

## Cheat sheet

| Task | Use |
|---|---|
| Join 1D arrays end to end | `np.concatenate([a, b])` or `np.hstack` |
| Add rows to a matrix | `np.concatenate(..., axis=0)` / `np.vstack` |
| Add columns to a matrix | `np.concatenate(..., axis=1)` / `np.hstack` |
| Build a matrix from 1D rows | `np.vstack([r1, r2])` or `np.stack` |
| Cut into n equal pieces | `np.split(a, n)` |
| Cut into n pieces, uneven ok | `np.array_split(a, n)` |
| Cut a matrix by rows / columns | `np.vsplit` / `np.hsplit` |

## Common pitfalls

- **Pass a list, not separate arguments.** `np.concatenate(a, b)` fails — it must be `np.concatenate([a, b])`. Same for every function here.
- **`concatenate` vs `stack`:** joining `(3,)` and `(3,)` gives `(6,)` with concatenate but `(2, 3)` with stack. Ask yourself: existing axis or new axis?
- **`np.split` demands equal division.** Reaching for it with a non-divisible length is the most common error in this chapter — use `array_split` when sizes may be ragged.
- **Repeated concatenation in a loop is slow** — each call copies everything. Collect pieces in a Python list and call `np.concatenate` (or `vstack`) once at the end.

---
