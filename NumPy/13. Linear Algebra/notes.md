# 13 — Linear Algebra Essentials

Linear algebra is where arrays stop being "lists of numbers" and become **vectors and matrices**. Every ML model you will ever train — linear regression, neural networks, PCA — runs on the handful of operations in this chapter.

## Dot product (1D)

Multiply element-wise, then sum. For `[1, 2, 3] . [4, 5, 6]`: `1*4 + 2*5 + 3*6 = 32`.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.dot(a, b))   # 32
print(a @ b)          # 32 — same thing, modern syntax
```

A dot product measures **alignment**: large when vectors point the same way, 0 when perpendicular. A model's prediction `weights . features` is exactly this.

## Matrix multiplication: `@` / np.matmul

Rows of the left matrix times columns of the right. **`*` is element-wise — a completely different operation** (chapter 05).

```python
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

print(A @ B)
# [[19 22]
#  [43 50]]

print(A * B)          # element-wise — not a matrix product!
# [[ 5 12]
#  [21 32]]
```

**Shapes must chain:** `(m, n) @ (n, p) -> (m, p)` — inner dimensions equal, outer dimensions survive. Matrix @ vector also works: `(2, 2) @ (2,) -> (2,)`.

```python
v = np.array([1, 1])
print(A @ v)          # [3 7]
```

`np.matmul(A, B)` is identical to `A @ B`; `np.dot` gives the same result for 1D/2D inputs.

## Transpose recap

`A.T` flips rows and columns (chapter 07). In practice it exists to **make shapes chain**: when `X @ W` fails, one operand usually needs a `.T`.

```python
print(A.T)
# [[1 3]
#  [2 4]]
```

## np.linalg: det and inv

- **`np.linalg.det(A)`** — the determinant. If it is 0 the matrix is *singular*: it cannot be inverted.
- **`np.linalg.inv(A)`** — the inverse, satisfying `inv(A) @ A = I` (identity).

```python
A = np.array([[2, 1],
              [1, 3]])

print(np.linalg.det(A))       # 5.000000000000001 — tiny float error is normal
print(np.linalg.inv(A))
# [[ 0.6 -0.2]
#  [-0.2  0.4]]
```

## Worked example: solving two equations

Solve the system:

```
2x + 1y = 5
1x + 3y = 10
```

Written as matrices this is `A @ [x, y] = b` — and `np.linalg.solve` finds the unknowns:

```python
A = np.array([[2, 1],
              [1, 3]])
b = np.array([5, 10])

solution = np.linalg.solve(A, b)
print(solution)        # [1. 3.]   ->  x = 1, y = 3

print(A @ solution)    # [ 5. 10.] — plug back in: matches b
```

Mathematically `inv(A) @ b` gives the same answer, but **always prefer `solve`** — it is faster and numerically more stable, and this exact pattern (with hundreds of unknowns) is how linear regression is fitted.

## Eigenvalues and eigenvectors

An **eigenvector** of `A` is a direction the matrix only *stretches*, never rotates: `A @ v = lambda * v`. The stretch factor `lambda` is the **eigenvalue**.

```python
A = np.array([[2, 0],
              [0, 3]])

values, vectors = np.linalg.eig(A)
print(values)    # [2. 3.]
print(vectors)   # each COLUMN is one eigenvector
# [[1. 0.]
#  [0. 1.]]
```

This diagonal matrix stretches the x-axis by 2 and the y-axis by 3 — so the axes themselves are the eigenvectors. Why care: **PCA** finds the eigenvectors of a dataset's covariance matrix; the directions with the biggest eigenvalues are the "principal components" that summarize the data.

## Norm — the length of a vector

`np.linalg.norm(v)` is the Euclidean length: for `[3, 4]`, `sqrt(9 + 16) = 5`.

```python
v = np.array([3, 4])
print(np.linalg.norm(v))          # 5.0

p1 = np.array([0, 0])
p2 = np.array([6, 8])
print(np.linalg.norm(p2 - p1))    # 10.0 — distance between two points
```

`norm(a - b)` is the distance between points — the heart of k-nearest-neighbors and clustering. Norms of weight vectors also drive regularization (penalizing "large" models).

## Why this matters for ML

| ML concept | The linear algebra underneath |
|---|---|
| Model prediction | `X @ weights` — one matmul for *all* samples |
| Neural network layer | `activation(X @ W + b)` — matmul plus broadcasting |
| Linear regression fit | solving `A @ w = b` (a `solve`-style problem) |
| PCA / dimensionality reduction | eigenvectors of the covariance matrix |
| kNN, clustering | `norm(a - b)` distances |
| Regularization | norms of the weight vector |

## Common pitfalls

- **`*` vs `@` — the classic bug.** Element-wise `*` runs happily on square matrices and returns the *wrong* answer silently. Matrix product is always `@`.
- **Shape chaining:** `(m, n) @ (n, p)` — if the inner numbers differ you get "matmul: ... mismatch"; the fix is usually a `.T` on one side.
- **Never invert to solve.** `np.linalg.solve(A, b)` beats `inv(A) @ b` in speed and accuracy every time.
- **Singular matrices raise `LinAlgError`** on `inv`/`solve`. Check `np.linalg.det(A)` — a determinant of (nearly) 0 means the system has no unique solution.
- **`eig` returns eigenvectors as COLUMNS** of the matrix — `vectors[:, 0]` is the first eigenvector, not `vectors[0]`.

---
