# Pandas Handbook

## What is pandas?

**pandas** is the standard Python library for working with tabular data — anything you could imagine living in a spreadsheet or a database table. It gives you fast, expressive tools to **load** data (CSV, Excel, JSON, SQL, ...), **explore** it (shapes, types, statistics), **clean** it (missing values, wrong formats, duplicates), and **transform** it (select, filter, combine, group, reshape). Under the hood it is built on NumPy, so operations are vectorized: you describe *what* you want done to a whole column, and pandas does it without you writing loops.

```python
import pandas as pd   # the universal import convention
```

## Series vs DataFrame

Pandas has two core data structures. A **Series** is a one-dimensional labeled array — think of it as a single column: values plus an index that labels each value. A **DataFrame** is a two-dimensional table — rows and columns — and is really just a collection of Series that share the same row index. Almost everything you do in pandas is either "operate on a DataFrame" or "pull out a Series (one column) and operate on that." When you select one column from a DataFrame you get a Series back; when you select several columns you get a smaller DataFrame.

## Chapter roadmap

| Chapter | Topic | Folder / files |
|---|---|---|
| 01 | Series and DataFrames | `1 Data Structure\` — `Series.py`, `DataFrames.py`, `notes.md` |
| 02 | Reading Data (CSV, Excel, JSON) | `2 Read Data\` — `read_csv.py`, `read_excel.py`, `read_json.py`, `notes.md` |
| 03 | Saving Data | `3 Save Data\` — `save_to_csv.py`, `save_to_excel.py`, `save_to_json.py`, `notes.md` |
| 04 | Exploring and Analyzing Data | `4 Data Analysis\` — `data_analysis.py`, `notes.md` |
| 05 | Selecting and Filtering Data | `5 Data Manipulation\` — `1_selecting_data.py`, `2_filtering_data.py`, `notes.md` |
| 06 | Cleaning Data | `6 Cleaning Data\` — `1_empty_cell.py`, `2_wrong_format.py`, `3_wrong_data.py`, `4_removing_duplicates.py`, `notes.md` |
| 07 | Combining Data (merge, join, concat) | `7 Combining Data\` — `combining_data.py`, `notes.md` |
| 08 | GroupBy and Aggregation | `8 GroupBy and Aggregation\` — `groupby_aggregation.py`, `notes.md` |
| 09 | Reshaping Data (pivot, pivot_table, melt) | `9 Reshaping Data\` — `reshaping_data.py`, `notes.md` |
| 10 | Time Series Basics | `10 Time Series\` — `time_series.py`, `notes.md` |
| 11 | apply, map and Custom Functions | `11 Apply and Custom Functions\` — `apply_custom_functions.py`, `notes.md` |

## Sample data files

The example code in the chapters uses real files that live in the **root of this Pandas folder**:

- `data.csv` — a clean workout dataset (Duration, Pulse, Maxpulse, Calories)
- `sales_data_sample.csv` — a larger sales dataset (needs `encoding="latin1"`); its `ORDERDATE`, `SALES`, `PRODUCTLINE` and `COUNTRY` columns power the groupby, reshaping and time-series chapters
- `sample_Data.json` — a JSON list of product records
- `practice_data.xlsx` — an Excel practice workbook
- `wrong_data.csv` — a deliberately messy dataset (missing values, quoted dates, one absurd Duration, duplicate rows) used throughout the cleaning chapter

**Run the scripts from this folder** (the one containing the data files), otherwise relative paths like `"data.csv"` will not resolve.

## How to study

1. **Read a chapter's `notes.md` first**, then open the matching `.py` file and uncomment one section at a time to run it.
2. **Type the examples yourself** rather than copy-pasting — the muscle memory for `df[...]`, `loc`, and boolean masks only comes from typing them.
3. **Break things on purpose.** Change a column name, remove a condition's parentheses, read a file with the wrong encoding, merge on a duplicated key — the errors you cause deliberately are the ones you will recognize later.
4. Work in order: chapters 01–03 are mechanics (structures, load, save), 04 is exploration, 05–06 are the daily bread of real data work, 07–09 teach you to combine, aggregate and reshape tables, and 10–11 finish with dates and custom functions.
5. After chapter 06, do a first mini-project: load `wrong_data.csv`, clean it end to end, analyze it, and save the cleaned result to a new file.
6. After chapter 11, do the capstone: load `sales_data_sample.csv`, parse `ORDERDATE`, and answer real questions — monthly revenue trend, top countries per product line (`groupby` + `pivot_table`), and a 3-month rolling average — using every chapter along the way.
