# Python Handbook

Personal study notes and practice code for Python, written from a backend developer's point of view. The handbook has three parts:

- **Part I: Core Python.** The language itself: variables, input, operators, data types (strings, lists, tuples, sets, dictionaries), conditionals, loops, functions, file handling, OOP, exceptions, scope, and the standard-library modules used most in backend work (`os`, `shutil`, `json`, `datetime`, `re`, `math`, `logging`, `typing`, `asyncio`). An `Exercises` folder has practice problems and small projects.
- **Part II: NumPy (13 chapters).** Fast numerical computing with the `ndarray`: creating arrays, random numbers, indexing, reshaping, broadcasting, sorting, file I/O, and linear algebra.
- **Part III: Pandas (11 chapters).** Working with tabular data: reading and saving files, exploring, selecting, cleaning, combining, grouping, reshaping, time series, and custom functions.

The parts are meant to be read in order. Pandas is built on NumPy, and both assume you're comfortable with core Python data types, functions, and loops.

## Repository structure

```
1. Python/
├── Core Python/      # Part I: language fundamentals + Exercises + Python-Handbook.pdf
├── NumPy/            # Part II: README.md, NumPy-Handbook.pdf, chapters 1–13
└── Pandas/           # Part III: README.md, Pandas-Handbook.pdf, chapters 1–11, sample data
```

## Part I: Core Python

| # | Topic | Folder |
|---|-------|--------|
| 01 | Variables | [`Core Python/1. Variables in Python`](Core%20Python/1.%20Variables%20in%20Python) |
| 02 | Taking Input from the User | [`Core Python/2. Input From user`](Core%20Python/2.%20Input%20From%20user) |
| 03 | Operators (arithmetic, assignment, comparison, logical, identity, membership) | [`Core Python/3. Operators`](Core%20Python/3.%20Operators) |
| 04 | Data Types, Type Checking and Typecasting: strings, lists, tuples, sets, dictionaries | [`Core Python/4. Data Types in Python`](Core%20Python/4.%20Data%20Types%20in%20Python) |
| 05 | Conditional Statements (`if`/`elif`/`else`, nesting, `match`-`case`) | [`Core Python/5. Conditional Statements`](Core%20Python/5.%20Conditional%20Statements) |
| 06 | Loops (`for`, `while`) | [`Core Python/6. Loops in Python`](Core%20Python/6.%20Loops%20in%20Python) |
| 07 | Functions, Lambda Functions and Built-in Functions | [`Core Python/7. Function in python`](Core%20Python/7.%20Function%20in%20python) |
| 08 | File Handling | [`Core Python/8. File Handling in Python`](Core%20Python/8.%20File%20Handling%20in%20Python) |
| 09 | OOP: classes and objects, abstraction, encapsulation, inheritance, polymorphism, getters/setters/deleters | [`Core Python/9. OOPS`](Core%20Python/9.%20OOPS) |
| 10 | Exception Handling and Built-in Exceptions | [`Core Python/10. Exception Handling`](Core%20Python/10.%20Exception%20Handling) |
| 11 | Scope | [`Core Python/11. Scope`](Core%20Python/11.%20Scope) |
| 12 | Modules: custom modules, `datetime`, `json`, `math`, `os`, `re`, `shutil`, `logging`, `typing`, `asyncio` | [`Core Python/12. Modules`](Core%20Python/12.%20Modules) |
| — | Exercises: practice for each topic, plus small projects (number guessing game, file organizer, file encryption) | [`Core Python/Exercises`](Core%20Python/Exercises) |

The full write-up is in [`Core Python/Python-Handbook.pdf`](Core%20Python/Python-Handbook.pdf).

## Part II: NumPy

| # | Chapter | Folder |
|---|---------|--------|
| 01 | Introduction | `NumPy/1. Introduction` |
| 02 | Creating Arrays | `NumPy/2. Creating Arrays` |
| 03 | Random Numbers | `NumPy/3. Random Numbers` |
| 04 | Array Properties | `NumPy/4. Array Properties` |
| 05 | Math and Aggregations | `NumPy/5. Math and Aggregations` |
| 06 | Indexing and Slicing | `NumPy/6. Indexing and Slicing` |
| 07 | Reshaping Arrays | `NumPy/7. Reshaping Arrays` |
| 08 | Modifying Arrays | `NumPy/8. Modifying Arrays` |
| 09 | Broadcasting | `NumPy/9. Broadcasting` |
| 10 | Joining and Splitting | `NumPy/10. Joining and Splitting` |
| 11 | Sorting and Searching | `NumPy/11. Sorting and Searching` |
| 12 | File I/O | `NumPy/12. File IO` |
| 13 | Linear Algebra | `NumPy/13. Linear Algebra` |

Each chapter has a `notes.md` and a runnable `.py` file. See [`NumPy/README.md`](NumPy/README.md) for the full introduction and [`NumPy/NumPy-Handbook.pdf`](NumPy/NumPy-Handbook.pdf) for the compiled handbook.

## Part III: Pandas

| # | Chapter | Folder |
|---|---------|--------|
| 01 | Series and DataFrames | `Pandas/1 Data Structure` |
| 02 | Reading Data (CSV, Excel, JSON) | `Pandas/2 Read Data` |
| 03 | Saving Data | `Pandas/3 Save Data` |
| 04 | Exploring and Analyzing Data | `Pandas/4 Data Analysis` |
| 05 | Selecting and Filtering Data | `Pandas/5 Data Manipulation` |
| 06 | Cleaning Data | `Pandas/6 Cleaning Data` |
| 07 | Combining Data (merge, join, concat) | `Pandas/7 Combining Data` |
| 08 | GroupBy and Aggregation | `Pandas/8 GroupBy and Aggregation` |
| 09 | Reshaping Data (pivot, pivot_table, melt) | `Pandas/9 Reshaping Data` |
| 10 | Time Series Basics | `Pandas/10 Time Series` |
| 11 | apply, map and Custom Functions | `Pandas/11 Apply and Custom Functions` |

Each chapter has a `notes.md` and runnable `.py` files. The sample datasets (`data.csv`, `sales_data_sample.csv`, `sample_Data.json`, `practice_data.xlsx`, `wrong_data.csv`) are in the root of the `Pandas` folder. See [`Pandas/README.md`](Pandas/README.md) for details and [`Pandas/Pandas-Handbook.pdf`](Pandas/Pandas-Handbook.pdf) for the compiled handbook.

## Getting started

You'll need Python 3.10 or newer, because the conditionals chapter uses `match`-`case`.

```bash
# create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux

# install the libraries used in Parts II and III
pip install numpy pandas openpyxl
```

Run any example from inside its chapter folder, for example:

```bash
cd "Pandas/2 Read Data"
python read_csv.py
```

## How to study

1. **Work through the parts in order.** Core Python comes first, then NumPy, then Pandas.
2. **Type the examples yourself** rather than only reading them.
3. **Predict the output before running** each script, then compare.
4. **Do the exercises.** After each Core Python topic, solve the matching file in `Exercises`.
5. **Change things and break them.** Tweak values, pass the wrong types, and read the error messages.
