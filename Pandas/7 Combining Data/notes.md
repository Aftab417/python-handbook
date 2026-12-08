# 07 — Combining Data (merge, join, concat)

Real projects rarely keep everything in one table. Data arrives split by month, by file, or normalized into separate tables the way a database stores it. Pandas has three tools for putting tables back together: **`pd.concat`** stacks DataFrames, **`pd.merge`** does SQL-style joins on key columns, and **`df.join`** is a shortcut for merging on the index. The examples use these two tables:

```python
import pandas as pd

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "name": ["Ali", "Ahmad", "Taha", "Haider"],
    "city": ["Lahore", "Karachi", "Islamabad", "Multan"],
})

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "customer_id": [1, 2, 2, 3, 5],   # 4 has no order, 5 has no customer
    "amount": [2500, 4000, 1500, 3200, 900],
})
```

## `pd.concat` — stacking tables

### Rows (default, `axis=0`)

`concat` glues DataFrames on top of each other, matching columns **by name**, not by position:

```python
jan = pd.DataFrame({"product": ["Pen", "Book"], "sold": [10, 3]})
feb = pd.DataFrame({"product": ["Pen", "Bag"], "sold": [7, 5]})

both = pd.concat([jan, feb])
print(both)        # index repeats: 0, 1, 0, 1
```

The original index labels come along for the ride. If they are meaningless row numbers, ask for a fresh index:

```python
both = pd.concat([jan, feb], ignore_index=True)   # index 0, 1, 2, 3
```

If one DataFrame has a column the other lacks, the missing cells become `NaN` — `concat` never drops data silently.

### Columns (`axis=1`)

`axis=1` places DataFrames side by side, aligned on the **row index**:

```python
left = pd.DataFrame({"name": ["Ali", "Ahmad"]})
right = pd.DataFrame({"age": [20, 22]})
print(pd.concat([left, right], axis=1))
```

Alignment is by index label — if the indexes do not line up, you get `NaN` holes, not an error.

## `pd.merge` — SQL-style joins

`merge` matches rows of two tables on a **key** column. The `how` parameter decides which keys survive:

```python
inner = pd.merge(customers, orders, on="customer_id")               # how="inner" is the default
left  = pd.merge(customers, orders, on="customer_id", how="left")   # all customers
right = pd.merge(customers, orders, on="customer_id", how="right")  # all orders
outer = pd.merge(customers, orders, on="customer_id", how="outer")  # everything
```

With our tables: `inner` drops customer 4 (no order) *and* order 105 (unknown customer 5); `left` keeps Haider with `NaN` amount; `right` keeps order 105 with `NaN` name; `outer` keeps both.

| `how=` | Keeps | Missing side becomes |
|---|---|---|
| `"inner"` | keys present in **both** tables | (rows dropped) |
| `"left"` | every row of the **left** table | `NaN` in right-hand columns |
| `"right"` | every row of the **right** table | `NaN` in left-hand columns |
| `"outer"` | every key from **either** table | `NaN` wherever a side is absent |

### Keys with different names — `left_on` / `right_on`

When the key column is named differently in each table, name both sides:

```python
payments = pd.DataFrame({"cust_id": [1, 2, 4], "paid": [2500, 5500, 700]})

result = pd.merge(customers, payments,
                  left_on="customer_id", right_on="cust_id", how="left")
result = result.drop(columns="cust_id")   # both key columns survive; keep one
```

### If you know SQL

| SQL | pandas |
|---|---|
| `SELECT * FROM a INNER JOIN b ON a.k = b.k` | `pd.merge(a, b, on="k")` |
| `LEFT JOIN` | `pd.merge(a, b, on="k", how="left")` |
| `RIGHT JOIN` | `pd.merge(a, b, on="k", how="right")` |
| `FULL OUTER JOIN` | `pd.merge(a, b, on="k", how="outer")` |
| `a.k = b.other_name` | `left_on="k", right_on="other_name"` |
| `UNION ALL` | `pd.concat([a, b], ignore_index=True)` |

## `df.join` — merging on the index

`join` merges the *other* table's **index** against the calling table — by default a left join. It shines when one table's key is already its index:

```python
cust_idx = customers.set_index("customer_id")
order_totals = orders.groupby("customer_id")["amount"].sum().to_frame("total_amount")

print(cust_idx.join(order_totals))                # left join on the shared index
print(cust_idx.join(order_totals, how="inner"))
```

Anything `join` does, `merge` can do with `left_index=True, right_index=True` — `join` is just less typing.

## The duplicate-key pitfall

If a key value appears *m* times in the left table and *n* times in the right, the merge emits **m × n rows** for that key. With duplicated keys on both sides the row count silently explodes:

```python
left = pd.DataFrame({"key": ["a", "a"], "l_val": [1, 2]})
right = pd.DataFrame({"key": ["a", "a"], "r_val": [10, 20]})
print(pd.merge(left, right, on="key"))   # 4 rows from one key!
```

Protect yourself with `validate=` — it raises a `MergeError` instead of exploding:

```python
pd.merge(customers, orders, on="customer_id", validate="one_to_many")   # ok
pd.merge(left, right, on="key", validate="one_to_one")                  # raises
```

## Common pitfalls

- **Merging on duplicated keys multiplies rows.** Check `df["key"].duplicated().any()` first, or pass `validate="one_to_one"` / `"one_to_many"`.
- **Overlapping non-key columns get renamed** with `_x` / `_y` suffixes. Control them with `suffixes=("_cust", "_ord")`, or drop/rename before merging.
- **Inner join silently drops rows.** If the result is shorter than expected, re-run with `how="outer", indicator=True` — the `_merge` column shows which side each row came from.
- **`concat` with `axis=1` aligns on the index**, not on row order. Two tables that "look" aligned but have different indexes produce `NaN` stripes — `reset_index(drop=True)` both first if you really mean positional.
- **Forgetting `ignore_index=True`** after a row-wise concat leaves duplicate index labels, and a later `df.loc[0]` returns *multiple* rows.
- **`join` joins on the index by default** — calling it on two default-indexed tables joins row 0 to row 0, which is rarely what you meant. Use `merge` with `on=` for column keys.

## Try it

1. Build a third table `cities = pd.DataFrame({"city": [...], "country": [...]})` and chain two merges so each order row ends with a `country` column.
2. Merge `customers` and `orders` with `how="outer", indicator=True` and filter for rows where `_merge != "both"` — these are your data-quality problems.
3. Duplicate one `customer_id` inside `customers` on purpose, re-run the inner merge, and explain the row count. Then add `validate="one_to_many"` and watch it catch the bug.
