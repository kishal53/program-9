# Sales Data Analyzer

A menu-driven, object-oriented Python tool for analyzing and visualizing sales data using **Pandas**, **NumPy**, **Matplotlib**, and **Seaborn**.

The entire application is encapsulated in a single class, `SalesDataAnalyzer`, and runs through an interactive console menu — no coding required to explore, clean, analyze, and visualize your dataset.

---

## Features

- **Data Loading** — Load any CSV sales dataset with error handling for missing/invalid files.
- **Data Exploration** — View head/tail rows, column names, data types, and dataset info.
- **Missing Data Handling** — Detect, fill (mean), drop, or replace missing values.
- **DataFrame Operations** — NumPy array indexing/slicing/math, combining (concat/merge), splitting by category, searching, sorting, and filtering.
- **Descriptive Statistics** — `describe()`, standard deviation, variance, quantiles, and pivot tables.
- **Data Visualization** — Bar, line, scatter, pie, histogram, and stack plots (Matplotlib), plus heatmaps and box plots (Seaborn).
- **Save Visualizations** — Export any generated plot to an image file (PNG, JPG, etc.).

---

## Requirements

- Python 3.10+ (uses `match`/`case` syntax)
- Jupyter Notebook, Google Colab, or any Python environment

### Dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

---

## Getting Started

1. Download a sales dataset (e.g. from [Kaggle](https://www.kaggle.com/)) or use a synthetic dataset with columns such as `Date`, `Product`, `Sales`, `Region`, `Profit`.
2. Place the CSV file in the same folder as `your_file.py` (or the same Colab working directory).
3. Run the script:

```bash
python your_file.py
```

4. When prompted, enter the path to your dataset, e.g. `your_file.csv`.

---

## Project Structure

```
your_file.py     # Main program (SalesDataAnalyzer class + menu-driven interface)
your_file.csv    # Your dataset (add this yourself)
README.md        # Project documentation
```

---

## Class Overview: `SalesDataAnalyzer`

| Method                       | Description                                              |
|-------------------------------|------------------------------------------------------------|
| `__init__()`                  | Initializes the object and its data container            |
| `__del__()`                   | Cleans up when the object is destroyed                   |
| `load_data(file_path)`        | Loads a CSV file into a DataFrame                         |
| `explore_data()`              | Displays rows, columns, data types, and dataset info      |
| `clean_data()`                | Handles missing values (view, fill, drop, replace)        |
| `mathematical_operations()`   | Demonstrates NumPy array indexing, slicing, and math      |
| `combine_data()`              | Combines the dataset with another using concat/merge      |
| `split_data()`                | Splits the dataset by a chosen column (e.g. Region)        |
| `search_sort_filter()`        | Searches, sorts, and filters records                       |
| `aggregate_functions()`       | Applies sum, mean, and count (optionally grouped)          |
| `statistical_analysis()`      | Computes descriptive statistics and pivot tables            |
| `create_pivot_table()`        | Generates a pivot table summary                            |
| `visualize_data()`            | Creates Matplotlib/Seaborn plots                            |
| `save_visualization()`        | Saves the most recent plot to an image file                 |

---

## Menu Options

```
========== Data Analysis & Visualization Program ==========
Please select an option:
1. Load Dataset
2. Explore Data
3. Perform DataFrame Operations
4. Handle Missing Data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save Visualization
8. Exit
=============================================================
```

Each option opens its own guided sub-menu (e.g., choosing a plot type, a column to sort by, or an aggregation function), so no prior knowledge of the underlying code is needed to use the tool.

---

## Example Session

```
Enter your choice: 1

== Load Dataset ==
Enter the path of the dataset (CSV file): your_file.csv
Dataset loaded successfully!

Enter your choice: 2

== Explore Data ==
1. Display the first 5 rows
...
Enter your choice: 1

   SalesID   Product   Region   Sales  Year
0      101  Product A   North     500  2022
1      102  Product B    East     600  2022
...
```

---

## Notes

- The dataset is **not included** — download one from Kaggle (or create a synthetic one) and place it alongside the script before running.
- All plots are generated on demand and can be saved via **Option 7** after being viewed.
- The program can be exited safely at any time from the main menu (**Option 8**).

---

## License

This project is intended for educational use as part of a Pandas/data visualization coursework assignment.
