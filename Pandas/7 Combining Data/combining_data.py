
import pandas as pd


##################----------------  Combining Data (merge, join, concat)  ------------------###############

#  Real projects rarely keep everything in one table. Data arrives split by month,
#  by file, or normalized into separate tables (customers / orders).
#  Pandas gives three tools to put tables back together:

#  1. pd.concat()  ->  stack DataFrames (rows or columns).
#  2. pd.merge()   ->  SQL-style joins on key columns.
#  3. df.join()    ->  shortcut for merging on the index.


#  Shared DataFrames used by the sections below (keep these lines uncommented).

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4],
    "name": ["Ali", "Ahmad", "Taha", "Haider"],
    "city": ["Lahore", "Karachi", "Islamabad", "Multan"],
})

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105],
    "customer_id": [1, 2, 2, 3, 5],   # note: 4 has no order, 5 has no customer
    "amount": [2500, 4000, 1500, 3200, 900],
})




##################----------------  pd.concat()  stacking rows  ------------------###############

#  concat glues DataFrames on top of each other. Columns are matched by NAME, not position.


# jan = pd.DataFrame({"product": ["Pen", "Book"], "sold": [10, 3]})
# feb = pd.DataFrame({"product": ["Pen", "Bag"], "sold": [7, 5]})

# both = pd.concat([jan, feb])
# print(both)                              # index repeats: 0, 1, 0, 1

# both = pd.concat([jan, feb], ignore_index=True)
# print(both)                              # fresh index: 0, 1, 2, 3




##################----------------  pd.concat()  side by side (axis=1)  ------------------###############

#  axis=1 places DataFrames next to each other, aligned on the row index.


# left = pd.DataFrame({"name": ["Ali", "Ahmad"]})
# right = pd.DataFrame({"age": [20, 22]})

# print(pd.concat([left, right], axis=1))




##################----------------  pd.merge()  inner join (default)  ------------------###############

#  merge matches rows of two DataFrames on a key column.
#  how="inner" (the default) keeps only keys present in BOTH tables.


# result = pd.merge(customers, orders, on="customer_id")
# print(result)              # customer 4 (no order) and order 105 (customer 5) both disappear




##################----------------  pd.merge()  left, right, outer  ------------------###############


# print(pd.merge(customers, orders, on="customer_id", how="left"))    # all customers, NaN amount for Haider
# print(pd.merge(customers, orders, on="customer_id", how="right"))   # all orders, NaN name for order 105
# print(pd.merge(customers, orders, on="customer_id", how="outer"))   # everything from both sides




##################----------------  pd.merge()  different key names: left_on / right_on  ------------------###############

#  When the key column is named differently in each table, name both sides.


# payments = pd.DataFrame({
#     "cust_id": [1, 2, 4],
#     "paid": [2500, 5500, 700],
# })

# result = pd.merge(customers, payments, left_on="customer_id", right_on="cust_id", how="left")
# print(result)              # both key columns survive; drop one if you want:
# print(result.drop(columns="cust_id"))




##################----------------  df.join()  merging on the index  ------------------###############

#  join is a convenience method: it merges the OTHER table's index against
#  the calling table (by default a left join on the index).


# cust_idx = customers.set_index("customer_id")
# order_totals = orders.groupby("customer_id")["amount"].sum().to_frame("total_amount")

# print(cust_idx.join(order_totals))                  # left join on customer_id index
# print(cust_idx.join(order_totals, how="inner"))     # inner join variant




##################----------------  Pitfall: duplicate keys multiply rows  ------------------###############

#  If a key value appears m times on the left and n times on the right,
#  the merge produces m * n rows for that key. Duplicated keys on both
#  sides can silently explode the row count.


# left = pd.DataFrame({"key": ["a", "a"], "l_val": [1, 2]})
# right = pd.DataFrame({"key": ["a", "a"], "r_val": [10, 20]})

# print(pd.merge(left, right, on="key"))       # 2 x 2 = 4 rows from a single key!

#  Guard against this with validate= — it raises instead of exploding:

# print(pd.merge(customers, orders, on="customer_id", validate="one_to_many"))   # ok
# print(pd.merge(left, right, on="key", validate="one_to_one"))                  # raises MergeError
