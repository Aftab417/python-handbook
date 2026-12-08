# 01 — NumPy Arrays: Introduction

## What is a NumPy array?

A NumPy array (**ndarray**) is:

- A **homogeneous** collection of elements — every element has the same data type (`dtype`).
- Stored in **contiguous memory** — one solid block of raw values, not scattered objects.
- **Optimized for speed and math** — operations run as compiled C loops over the block.
- **N-dimensional** — the same object type represents 1D vectors, 2D matrices, 3D tensors, and beyond.

```python
import numpy as np   # standard convention: always import as np

arr = np.array([1, 2, 3, 4, 5])      # from a list
print(arr)                            # [1 2 3 4 5]

arr2 = np.array((1, 2, 3, 4))         # from a tuple — works the same
print(arr2)                           # [1 2 3 4]

print(type(arr))                      # <class 'numpy.ndarray'>
```

Note the printed form: `[1 2 3 4 5]` with **no commas**. That is how you spot an ndarray vs a plain list (`[1, 2, 3, 4, 5]`) in output.

## Why is it fast?

Two reasons, and they matter for everything that follows:

1. **No per-element type checking.** A Python list holds pointers to full Python objects; every `+` on list items re-discovers what type each object is. An ndarray knows its one `dtype` up front, so the loop is pure arithmetic.
2. **Vectorization.** Writing `arr * 2` hands the whole array to optimized C (and often SIMD) code. There is no Python-level loop at all. This style — whole-array expressions instead of `for` loops — is the single biggest habit to build.

```python
a = np.array([1, 2, 3])
print(a * 2)         # [2 4 6]  — no loop written, none needed
```

## Array vs list

| | Python list | NumPy array |
|---|---|---|
| Data types | Mixed allowed | Single type (homogeneous) |
| Memory | More (pointers + objects) | Less (packed raw values) |
| Speed | Slow for math | Fast (vectorized) |
| Dimensions | 1D (nested lists only *simulate* 2D) | True multi-dimensional |
| `a * 2` means | Repeat the list | Multiply every element |

That last row is a real trap:

```python
[1, 2, 3] * 2              # [1, 2, 3, 1, 2, 3]   — repetition
np.array([1, 2, 3]) * 2    # [2 4 6]              — math
```

## When to reach for NumPy

- Any time you have **many numbers of the same kind**: sensor readings, prices, pixels, model weights.
- Any time you catch yourself writing a `for` loop that does arithmetic on a list.
- As the entry ticket to pandas, scikit-learn, PyTorch, and TensorFlow — all of them speak ndarray.

## Common pitfalls

- **Mixing types silently upcasts.** `np.array([1, 2, "3"])` becomes an array of *strings* (`dtype='<U...'`), and `np.array([1, 2, 3.0])` becomes all floats. NumPy never keeps mixed types — it finds one dtype that fits everything.
- **`np.array(1, 2, 3)` is an error.** The elements must arrive as one sequence: `np.array([1, 2, 3])`.
- **Lists are not always wrong.** For small, mixed, frequently-growing collections, a list is the right tool. NumPy wins when data is large, numeric, and uniform.

---
