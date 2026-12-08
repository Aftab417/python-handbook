# 12 — Saving and Loading Arrays

Two families of formats:

- **Binary** (`.npy` / `.npz`) — fast, compact, keeps exact **dtype and shape**. Best when NumPy writes and NumPy reads.
- **Text** (`savetxt` / `loadtxt` / `genfromtxt`) — human-readable CSV-style files that Excel and other tools can open, but slower and limited to 1D/2D numeric data.

## np.save / np.load — one array, binary

```python
import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

np.save("my_array.npy", a)        # ".npy" is appended automatically if missing
loaded = np.load("my_array.npy")
print(loaded)
# [[1 2 3]
#  [4 5 6]]
print(loaded.dtype)               # int64 — dtype survives the round trip
```

The round trip is **lossless**: shape, dtype, every bit of every float. Text formats cannot promise that.

## np.savez — several arrays in one .npz file

Arrays are saved under **keyword names**; loading gives a dict-like object:

```python
x = np.array([1, 2, 3])
y = np.array([[1.5, 2.5],
              [3.5, 4.5]])

np.savez("bundle.npz", features=x, weights=y)

data = np.load("bundle.npz")
print(data.files)          # ['features', 'weights']
print(data["features"])    # [1 2 3]
```

Use `np.savez_compressed` for the same API with compression — worth it for large arrays. Typical use: saving a whole model checkpoint or a train/test split as one file.

## np.savetxt / np.loadtxt — CSV-style text

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])

np.savetxt("data.csv", m, delimiter=",", fmt="%d")
# file contents:
# 1,2,3
# 4,5,6

back = np.loadtxt("data.csv", delimiter=",")
print(back)
# [[1. 2. 3.]
#  [4. 5. 6.]]
```

Notes on the arguments:

- **`delimiter=","`** — the default is whitespace, so pass it on *both* save and load for CSV.
- **`fmt="%d"`** — without it, `savetxt` writes floats in scientific notation (`1.000000000000000000e+00`).
- **`skiprows=1`** on `loadtxt` skips a header line.
- `loadtxt` returns **floats by default**, even for integer-looking data — add `dtype=int` if you need integers.

## np.genfromtxt — text with missing values

`loadtxt` **crashes** on an empty field. `genfromtxt` reads the same formats but converts missing entries to `nan` — or to anything you pick:

```python
# messy.csv contains:
# 1,2,3
# 4,,6
# 7,8,

data = np.genfromtxt("messy.csv", delimiter=",")
print(data)
# [[ 1.  2.  3.]
#  [ 4. nan  6.]
#  [ 7.  8. nan]]

filled = np.genfromtxt("messy.csv", delimiter=",", filling_values=0)
print(filled)
# [[1. 2. 3.]
#  [4. 0. 6.]
#  [7. 8. 0.]]
```

Once `nan` is in the data, use the nan-aware aggregations: `np.nanmean`, `np.nansum`, `np.nanmax` — the plain versions return `nan` for the whole result.

## When to prefer pandas

NumPy text IO is fine for **purely numeric grids**. Reach for `pandas.read_csv` the moment a file has:

- **Column names / headers** you want to keep and refer to
- **Mixed types** — strings next to numbers, dates, categories
- **Serious missing data** handling (per-column fill rules, `dropna`)
- Big files (the pandas CSV parser is much faster) or other formats (Excel, JSON, SQL, Parquet)

Rule of thumb: *matrix of numbers -> NumPy; dataset with named columns -> pandas.* And `df.to_numpy()` hands you the ndarray back whenever the math starts.

## Cheat sheet

| Task | Use | Format |
|---|---|---|
| Save / load one array exactly | `np.save` / `np.load` | `.npy` binary |
| Save several arrays in one file | `np.savez` / `np.savez_compressed` | `.npz` binary |
| Write a CSV other tools can open | `np.savetxt(..., delimiter=",")` | text |
| Read a clean numeric CSV | `np.loadtxt(..., delimiter=",")` | text |
| Read a CSV with holes in it | `np.genfromtxt(..., delimiter=",")` | text |
| Named columns, mixed types | `pandas.read_csv` | anything |

## Common pitfalls

- **Forgetting `delimiter=","` on load.** `loadtxt`/`genfromtxt` default to whitespace and fail on commas with a confusing conversion error.
- **`savetxt` default format is scientific notation** — pass `fmt="%d"` or `fmt="%.2f"` for files a human will read.
- **Text loses precision; binary does not.** A float64 written with `fmt="%.2f"` comes back rounded. Use `.npy` when the data returns to NumPy.
- **`np.load` on an `.npz` gives a container, not an array** — index it by name (`data["features"]`), and check `data.files` when unsure.
- **`nan` poisons plain aggregations.** After `genfromtxt`, `data.mean()` may be `nan` — use `np.nanmean` or clean the data first.

---
