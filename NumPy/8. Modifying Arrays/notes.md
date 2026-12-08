# 08 — Modifying Arrays

NumPy arrays have a **fixed size** — you can change elements in place, but "adding" or "removing" elements always builds a **new array**. Every function in this chapter returns a new array and leaves the original untouched.

## Adding elements

### np.append — add at the end

```python
import numpy as np

a = np.array([1, 2, 3])
a2 = np.append(a, 99)

print(a2)   # [ 1  2  3 99]
print(a)    # [1 2 3]        — original unchanged
```

You can append multiple values (`np.append(a, [4, 5])`). Careful with 2D: **without `axis`, append flattens everything** to 1D; with `axis`, shapes must line up:

```python
m = np.array([[1, 2], [3, 4]])
np.append(m, [[5, 6]])            # [1 2 3 4 5 6]      — flattened!
np.append(m, [[5, 6]], axis=0)    # [[1 2] [3 4] [5 6]] — new row
```

### np.insert — add at a specific index

```python
a = np.array([10, 20, 30, 40])
b = np.insert(a, 2, 999)
print(b)   # [ 10  20 999  30  40]   — inserted BEFORE index 2
```

### Insert in 2D — axis matters

`axis=0` works on rows, `axis=1` on columns:

```python
arr = np.array([[1, 2],
                [3, 4]])

print(np.insert(arr, 1, [9, 9], axis=0))   # insert a ROW at index 1
# [[1 2]
#  [9 9]
#  [3 4]]

print(np.insert(arr, 1, [7, 7], axis=1))   # insert a COLUMN at index 1
# [[1 7 2]
#  [3 7 4]]
```

## Removing elements: np.delete

```python
a = np.array([10, 20, 30, 40])
b = np.delete(a, 1)          # remove the element at index 1
print(b)   # [10 30 40]

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print(np.delete(arr, 1, axis=0))   # delete row 1    -> [[1 2 3]]
print(np.delete(arr, 1, axis=1))   # delete column 1
# [[1 3]
#  [4 6]]
```

## Splitting arrays

```python
a = np.array([1, 2, 3, 4, 5, 6])
print(np.split(a, 3))
# [array([1, 2]), array([3, 4]), array([5, 6])]
```

`np.split` demands **equal parts** — splitting 5 elements into 3 raises an error. `np.array_split` relaxes that and makes the leftovers work:

```python
a = np.array([1, 2, 3, 4, 5])
print(np.array_split(a, 3))
# [array([1, 2]), array([3, 4]), array([5])]
```

### Splitting 2D arrays

```python
arr = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8]])

top, bottom = np.vsplit(arr, 2)    # vertical split: cuts between ROWS
print(top)      # [[1 2 3 4]]
print(bottom)   # [[5 6 7 8]]

left, right = np.hsplit(arr, 2)    # horizontal split: cuts between COLUMNS
print(left)     # [[1 2]
                #  [5 6]]
print(right)    # [[3 4]
                #  [7 8]]
```

## Concatenating arrays

`np.concatenate` joins a *list* of arrays end-to-end:

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.concatenate([a, b]))   # [1 2 3 4 5 6]
```

### Concatenating 2D — axis matters again

```python
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

print(np.concatenate([A, B], axis=0))   # stack vertically (add rows)
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]

print(np.concatenate([A, B], axis=1))   # side by side (add columns)
# [[1 2 5 6]
#  [3 4 7 8]]
```

Shorthand versions you will meet constantly:

```python
np.vstack([a, b])   # [[1 2 3]        — 1D inputs become rows
                    #  [4 5 6]]
np.hstack([a, b])   # [1 2 3 4 5 6]
np.stack([a, b])    # like vstack here, but general: creates a NEW axis
```

## Sorting

```python
a = np.array([3, 1, 2])

print(np.sort(a))   # [1 2 3]   — returns a sorted COPY
print(a)            # [3 1 2]   — unchanged

a.sort()            # method form sorts IN PLACE, returns None
print(a)            # [1 2 3]
```

On 2D arrays, `np.sort` sorts each row independently by default (`axis=-1`); `axis=0` sorts down each column. `np.argsort` returns the indexes that would sort — useful for reordering a second array to match.

## np.where — conditional selection

```python
a = np.array([10, 20, 30, 40, 50])

print(np.where(a > 25))            # (array([2, 3, 4]),)   — INDEXES where True
print(np.where(a > 25, a, 0))      # [ 0  0 30 40 50]      — if/else, element-wise
```

The three-argument form reads: *where the condition is True take from the second argument, otherwise the third*. It is the vectorized `if/else` and appears everywhere in feature engineering.

## Common pitfalls

- **Everything here returns a new array.** `np.append(a, 99)` without assignment changes nothing — capture the result.
- **`np.append` in a loop is O(n) each call** because it copies the whole array every time. Building up data? Append to a Python **list**, then call `np.array(list_)` once at the end.
- **Forgetting `axis` on 2D append/concatenate** silently flattens (append) or errors (concatenate). Decide rows (`axis=0`) vs columns (`axis=1`) first.
- **`np.split` requires equal parts** — reach for `np.array_split` when the division isn't exact.
- **`a.sort()` vs `np.sort(a)`.** The method mutates and returns `None`; assigning `a = a.sort()` destroys your array. The function returns a sorted copy.
