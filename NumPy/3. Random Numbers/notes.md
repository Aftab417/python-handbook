# 03 — Random Numbers

## The np.random module

`np.random` generates random numbers — the raw material for fake datasets, weight initialization, shuffling, and simulations. The classic functions below are everywhere in tutorials; the modern `Generator` API at the end is what new code should use.

## rand — uniform floats in [0, 1)

```python
import numpy as np

np.random.rand(3)        # e.g. [0.51 0.83 0.09]   — 3 floats between 0 and 1
np.random.rand(2, 3)     # 2x3 array of such floats
```

Note the quirk: `rand` takes dimensions as **separate arguments** (`rand(2, 3)`), not a shape tuple.

## randint — random integers

```python
np.random.randint(1, 10, size=5)        # e.g. [3 7 1 9 4]  — from 1 to 9
np.random.randint(1, 20, size=(2, 3))   # 2x3 array of ints from 1 to 19
np.random.randint(1, 10)                # a single int (no size given)
```

**The high end is exclusive**: `randint(1, 10)` can return 1 through 9, never 10. For a six-sided die you need `randint(1, 7)`.

## randn — standard normal distribution

```python
np.random.randn(5)       # e.g. [ 0.49 -0.14  0.65  1.52 -0.23]
np.random.randn(2, 3)    # 2x3 array
```

`randn` samples from the **standard normal (Gaussian) distribution** — mean 0, standard deviation 1. Values cluster around 0; roughly 99.7% land between -3 and 3. This bell shape is why it's the default for initializing neural-network weights.

## uniform — floats in any range

```python
np.random.uniform(10, 20, size=5)   # e.g. [13.2 19.7 10.4 15.5 17.8]
```

Like `rand`, but over `[low, high)` instead of `[0, 1)`.

## seed — reproducibility

Random numbers change on every run. In ML you usually want the **same "random" data every time** — so results, bugs, and experiments are reproducible. Seeding fixes the starting point of the generator:

```python
np.random.seed(42)
print(np.random.rand(5))
# [0.37454012 0.95071431 0.73199394 0.59865848 0.15601864]  — same on every run
```

Same seed, same sequence — on any machine. The seed applies to the calls *after* it, in order; a different number of intervening calls gives different results.

## How ML code uses random arrays

```python
np.random.seed(0)
X = np.random.rand(100, 3)       # fake dataset: 100 samples, 3 features
weights = np.random.randn(3)     # small random initial weights
y_pred = X @ weights             # matrix product: (100,3) @ (3,) -> (100,)
```

## The modern way: default_rng

Since NumPy 1.17 the recommended API is a **Generator object** — faster, statistically better, and it keeps the seed local instead of global:

```python
rng = np.random.default_rng(42)     # seed goes here, once

rng.random(3)                 # [0.77395605 0.43887844 0.85859792]   — replaces rand
rng.integers(1, 10, size=5)   # replaces randint (high still exclusive)
rng.normal(size=5)            # replaces randn
rng.uniform(10, 20, size=5)   # same as before

rng.choice([10, 20, 30], size=2)          # random picks from an array
arr = np.arange(5); rng.shuffle(arr)      # shuffle in place
```

Legacy `np.random.*` still works and is fine for practice, but new projects should create one `rng` and pass it around.

## Common pitfalls

- **`randint`/`integers` exclude the high value.** Off-by-one dice and index bugs come from forgetting this.
- **`rand(2, 3)` but `zeros((2, 3))`.** The legacy random functions take separate dimension arguments; most other NumPy functions take a shape tuple. (`rng.random((2, 3))` is consistent again — one more reason to use the new API.)
- **Seeding once does not freeze randomness forever** — it fixes the *sequence*. Insert an extra random call in the middle of your script and everything after it changes.
- **`np.random.seed` is global state.** Two libraries seeding it can fight each other; `default_rng` avoids this entirely.

---
