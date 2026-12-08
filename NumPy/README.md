# NumPy Handbook

## What is NumPy?

**NumPy** (Numerical Python) is the foundational library for numerical computing in Python. Its core object is the **ndarray** — an N-dimensional array that stores elements of a single data type in one contiguous block of memory and performs math on whole arrays at once, using fast compiled C loops instead of slow Python loops.

Almost the entire scientific Python ecosystem is built on top of it:

- **Data science** — pandas DataFrames are backed by NumPy arrays; every `df.mean()` or `df.values` call is NumPy underneath.
- **AI / machine learning** — scikit-learn takes NumPy arrays as input; TensorFlow and PyTorch tensors copy NumPy's API and convert to/from ndarrays freely. Datasets, weights, and predictions are all "arrays of numbers".
- **Backend work** — image processing, analytics endpoints, recommendation scoring, and any API that crunches numbers will be dramatically faster and use far less memory with NumPy than with plain Python lists.

If you learn one library before pandas, scikit-learn, or PyTorch, it should be this one — they all assume you can already think in arrays.

## ndarray vs Python list

A Python list is a general-purpose container: each slot holds a *pointer* to a full Python object, so elements can be mixed types but every operation pays object overhead. An ndarray stores raw values of one type, packed tightly together.

| Aspect | Python `list` | NumPy `ndarray` |
|---|---|---|
| Element types | Mixed (each item is an object) | One `dtype` for the whole array |
| Memory layout | Array of pointers to objects | Contiguous block of raw values |
| Memory use | High | Low (often 5–10x smaller) |
| Speed of math | Slow (Python-level loops) | Fast (vectorized C loops) |
| Math on whole collection | Needs a loop or comprehension | `arr * 2`, `arr + other` just work |
| Dimensions | 1D (nesting simulates more) | True N-dimensional with `shape` |

```python
import numpy as np

nums = [1, 2, 3]
print([x * 2 for x in nums])   # list: loop required -> [2, 4, 6]

arr = np.array([1, 2, 3])
print(arr * 2)                 # array: vectorized -> [2 4 6]
```

## Chapter roadmap

Each numbered folder is one chapter: a `notes.md` with the full explanation and a matching practice `.py` file with runnable examples.

| Ch | Folder | Practice file | Notes | Topic |
|---|---|---|---|---|
| 01 | `1. Introduction` | `intro.py` | `notes.md` | What NumPy is; ndarray vs list; first arrays |
| 02 | `2. Creating Arrays` | `creating_arrays.py` | `notes.md` | `array`, `zeros`, `ones`, `full`, `arange`, `linspace`, `eye` |
| 03 | `3. Random Numbers` | `random_numbers.py` | `notes.md` | Random values, ranges, choices, seeding |
| 04 | `4. Array Properties` | `array_properties.py` | `notes.md` | `shape`, `ndim`, `size`, `dtype`, memory layout |
| 05 | `5. Math and Aggregations` | `math_aggregations.py` | `notes.md` | Element-wise math, ufuncs, `sum`/`mean`/`std`, the axis rule |
| 06 | `6. Indexing and Slicing` | `indexing_slicing.py` | `notes.md` | Slices, fancy indexing, boolean masks, views vs copies |
| 07 | `7. Reshaping Arrays` | `reshaping.py` | `notes.md` | `reshape`, `ravel`/`flatten`, transpose, adding axes |
| 08 | `8. Modifying Arrays` | `modifying_arrays.py` | `notes.md` | Changing values, `append`/`insert`/`delete`, copies |
| 09 | `9. Broadcasting` | `broadcasting.py` | `notes.md` | The two rules, shape compatibility, normalizing columns |
| 10 | `10. Joining and Splitting` | `joining_splitting.py` | `notes.md` | `concatenate`, `vstack`/`hstack`, `stack`, `split` family |
| 11 | `11. Sorting and Searching` | `sorting_searching.py` | `notes.md` | `sort`, `argsort`, `where`, `argmax`, `searchsorted`, `unique` |
| 12 | `12. File IO` | `file_io.py` | `notes.md` | `.npy`/`.npz`, `savetxt`/`loadtxt`, `genfromtxt`, pandas handoff |
| 13 | `13. Linear Algebra` | `linear_algebra.py` | `notes.md` | `@`/`dot`, `inv`, `det`, `solve`, `eig`, `norm` — the ML core |

## How to study

1. **Work through the folders in order** — each chapter builds on the previous ones (broadcasting assumes the axis rule from chapter 05, linear algebra assumes reshaping from chapter 07).
2. **Read the chapter's `notes.md` first** — it explains the concepts with runnable examples and the expected output shown in comments.
3. **Then open the matching `.py` file in the same folder** and run it. Most examples are commented out — uncomment one block at a time, predict the output *before* running, then check.
4. **Break the examples.** Change a shape, an axis, an index. The errors NumPy raises (`ValueError: cannot reshape ...`, `IndexError`, broadcasting errors) teach as much as the successes.
5. **Re-run from a clean prompt** when confused about state — arrays are objects, and views vs copies (chapter 06) can make results look "wrong" if edits leak between experiments.

## Setup

```bash
pip install numpy
```

```python
import numpy as np   # the universal convention — always alias as np
print(np.__version__)
```
