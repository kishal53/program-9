"""
Sales Data Analysis & Visualization Program
--------------------------------------------
A single-file, menu-driven Sales Data Analyzer built with Pandas, NumPy,
Matplotlib and Seaborn. Run this file and follow the on-screen menu.

Place your dataset (CSV) in the same folder / Colab folder and enter its
path when prompted (e.g. your_file.csv).
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:
    """Encapsulates all sales data analysis and visualization functionality."""

    def __init__(self):
        """Constructor: initializes an empty DataFrame container."""
        self.data = None
        self.last_plot = None
        print("SalesDataAnalyzer object created.")

    def __del__(self):
        """Destructor: cleanup message when the object is destroyed."""
        print("SalesDataAnalyzer object destroyed. Cleanup complete.")

    # ------------------------------------------------------------------
    # Data Loading
    # ------------------------------------------------------------------
    def load_data(self, file_path):
        """Load data from a CSV file into self.data."""
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print(f"Error: File not found at '{file_path}'.")
        except Exception as e:
            print(f"Error while loading dataset: {e}")

    def _has_data(self):
        """Helper: check if data has been loaded before performing an operation."""
        if self.data is None:
            print("No dataset loaded. Please load a dataset first (Option 1).")
            return False
        return True

    # ------------------------------------------------------------------
    # Data Exploration
    # ------------------------------------------------------------------
    def explore_data(self):
        if not self._has_data():
            return

        print("\n== Explore Data ==")
        print("1. Display the first 5 rows")
        print("2. Display the last 5 rows")
        print("3. Display column names")
        print("4. Display data types")
        print("5. Display basic info")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                print(self.data.head())
            case "2":
                print(self.data.tail())
            case "3":
                print(list(self.data.columns))
            case "4":
                print(self.data.dtypes)
            case "5":
                print(self.data.info())
            case _:
                print("Invalid choice.")

    # ------------------------------------------------------------------
    # Data Cleaning / Missing Data Handling
    # ------------------------------------------------------------------
    def clean_data(self):
        if not self._has_data():
            return

        print("\n== Handle Missing Data ==")
        print("1. Display rows with missing values")
        print("2. Fill missing values with mean")
        print("3. Drop rows with missing values")
        print("4. Replace missing values with a specific value")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                missing_rows = self.data[self.data.isnull().any(axis=1)]
                if missing_rows.empty:
                    print("No missing values found in the dataset!")
                else:
                    print(missing_rows)
            case "2":
                numeric_cols = self.data.select_dtypes(include=np.number).columns
                self.data[numeric_cols] = self.data[numeric_cols].fillna(
                    self.data[numeric_cols].mean()
                )
                print("Missing values filled with column mean.")
            case "3":
                before = len(self.data)
                self.data = self.data.dropna()
                print(f"Dropped {before - len(self.data)} rows with missing values.")
            case "4":
                value = input("Enter the value to replace missing data with: ")
                self.data = self.data.fillna(value)
                print("Missing values replaced successfully.")
            case _:
                print("Invalid choice.")

    # ------------------------------------------------------------------
    # NumPy / Mathematical Operations, Combine, Split, Search-Sort-Filter,
    # Aggregate — grouped under "Perform DataFrame Operations"
    # ------------------------------------------------------------------
    def mathematical_operations(self):
        """Convert a numeric column to a NumPy array and demonstrate
        indexing, slicing and element-wise math operations."""
        col = input("Enter numeric column name for NumPy operations: ")
        if col not in self.data.columns:
            print(f"Column '{col}' not found.")
            return

        arr = self.data[col].to_numpy()
        print(f"\nNumPy array: {arr}")
        print(f"First element (indexing): {arr[0]}")
        print(f"First 3 elements (slicing): {arr[:3]}")
        print(f"Array + 10 (element-wise addition): {arr + 10}")
        print(f"Array * 2 (element-wise multiplication): {arr * 2}")

    def combine_data(self, other_dataframe=None):
        """Combine current DataFrame with another using concat/merge."""
        if other_dataframe is None:
            other_path = input("Enter path of the CSV to combine with: ")
            try:
                other_dataframe = pd.read_csv(other_path)
            except Exception as e:
                print(f"Error loading second dataset: {e}")
                return

        method = input("Combine using 'concat' or 'merge'? ").strip().lower()
        match method:
            case "concat":
                self.data = pd.concat([self.data, other_dataframe], ignore_index=True)
                print("DataFrames combined using concat.")
            case "merge":
                key = input("Enter the common column name to merge on: ")
                self.data = pd.merge(self.data, other_dataframe, on=key)
                print("DataFrames combined using merge.")
            case _:
                print("Invalid method.")

    def split_data(self):
        """Split the DataFrame into multiple DataFrames based on a column."""
        col = input("Enter column name to split data by (e.g. Region): ")
        if col not in self.data.columns:
            print(f"Column '{col}' not found.")
            return

        groups = dict(tuple(self.data.groupby(col)))
        for key, sub_df in groups.items():
            print(f"\n--- {col} = {key} ({len(sub_df)} rows) ---")
            print(sub_df.head())

    def search_sort_filter(self):
        """Search, sort and filter the dataset."""
        print("\n1. Search  2. Sort  3. Filter")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                col = input("Enter column name to search in: ")
                value = input("Enter value to search for: ")
                result = self.data[self.data[col].astype(str) == value]
                print(result if not result.empty else "No matching records found.")
            case "2":
                col = input("Enter column name to sort by: ")
                order = input("Ascending or Descending (A/D): ").strip().lower()
                ascending = order != "d"
                print(self.data.sort_values(by=col, ascending=ascending))
            case "3":
                col = input("Enter column name to filter by: ")
                value = input("Enter value to filter for: ")
                result = self.data[self.data[col].astype(str) == value]
                print(result if not result.empty else "No matching records found.")
            case _:
                print("Invalid choice.")

    def aggregate_functions(self):
        """Apply aggregate functions like sum, mean, count using groupby."""
        col = input("Enter numeric column to aggregate (e.g. Sales): ")
        group_col = input("Enter column to group by (leave blank for none): ")

        if group_col:
            grouped = self.data.groupby(group_col)[col]
            print(f"\nSum:\n{grouped.sum()}")
            print(f"\nMean:\n{grouped.mean()}")
            print(f"\nCount:\n{grouped.count()}")
        else:
            print(f"Sum: {self.data[col].sum()}")
            print(f"Mean: {self.data[col].mean()}")
            print(f"Count: {self.data[col].count()}")

    def perform_dataframe_operations(self):
        if not self._has_data():
            return

        print("\n== Perform DataFrame Operations ==")
        print("1. NumPy Array Operations (Indexing/Slicing/Math)")
        print("2. Combine Data")
        print("3. Split Data")
        print("4. Search, Sort, Filter")
        print("5. Aggregate Functions")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                self.mathematical_operations()
            case "2":
                self.combine_data()
            case "3":
                self.split_data()
            case "4":
                self.search_sort_filter()
            case "5":
                self.aggregate_functions()
            case _:
                print("Invalid choice.")

    # ------------------------------------------------------------------
    # Statistical Analysis
    # ------------------------------------------------------------------
    def statistical_analysis(self):
        if not self._has_data():
            return

        print("\n== Generate Descriptive Statistics ==")
        print("1. Describe Dataset")
        print("2. Standard Deviation")
        print("3. Variance")
        print("4. Percentiles / Quantiles")
        print("5. Create Pivot Table")
        choice = input("Enter your choice: ")

        match choice:
            case "1":
                print(self.data.describe())
            case "2":
                print(self.data.select_dtypes(include=np.number).std())
            case "3":
                print(self.data.select_dtypes(include=np.number).var())
            case "4":
                q = float(input("Enter quantile (0-1, e.g. 0.5): "))
                print(self.data.select_dtypes(include=np.number).quantile(q))
            case "5":
                self.create_pivot_table()
            case _:
                print("Invalid choice.")

    def create_pivot_table(self):
        """Generate a pivot table for data summarization."""
        values = input("Enter column to aggregate (values), e.g. Sales: ")
        index = input("Enter column for rows (index), e.g. Region: ")
        columns = input("Enter column for columns (leave blank for none): ")
        agg = input("Enter aggregation function (sum/mean/count): ").strip() or "sum"

        try:
            pivot = pd.pivot_table(
                self.data,
                values=values,
                index=index,
                columns=columns if columns else None,
                aggfunc=agg,
            )
            print(pivot)
        except Exception as e:
            print(f"Error creating pivot table: {e}")

    # ------------------------------------------------------------------
    # Data Visualization
    # ------------------------------------------------------------------
    def visualize_data(self):
        if not self._has_data():
            return

        print("\n== Data Visualization ==")
        print("1. Bar Plot")
        print("2. Line Plot")
        print("3. Scatter Plot")
        print("4. Pie Chart")
        print("5. Histogram")
        print("6. Stack Plot")

        choice = input("Enter your choice: ")

        match choice:
            case "1":
                x = input("Enter x-axis column name: ")
                y = input("Enter y-axis column name: ")
                plt.figure()
                plt.bar(self.data[x], self.data[y])
                plt.xlabel(x)
                plt.ylabel(y)
                plt.title(f"Bar Plot: {y} vs {x}")
                plt.legend([y])
                print("Generating bar plot...")
                plt.show()
                print("Bar plot displayed successfully!")

            case "2":
                x = input("Enter x-axis column name: ")
                y = input("Enter y-axis column name: ")
                plt.figure()
                plt.plot(self.data[x], self.data[y])
                plt.xlabel(x)
                plt.ylabel(y)
                plt.title(f"Line Plot: {y} vs {x}")
                plt.legend([y])
                print("Generating line plot...")
                plt.show()
                print("Line plot displayed successfully!")

            case "3":
                x = input("Enter x-axis column name: ")
                y = input("Enter y-axis column name: ")
                plt.figure()
                plt.scatter(self.data[x], self.data[y])
                plt.xlabel(x)
                plt.ylabel(y)
                plt.title(f"Scatter Plot: {y} vs {x}")
                print("Generating scatter plot...")
                plt.show()
                print("Scatter plot displayed successfully!")

            case "4":
                col = input("Enter column name for Pie Chart values: ")
                labels_col = input("Enter column name for Pie Chart labels: ")
                plt.figure()
                plt.pie(self.data[col], labels=self.data[labels_col], autopct="%1.1f%%")
                plt.title(f"Pie Chart of {col}")
                print("Generating pie chart...")
                plt.show()
                print("Pie chart displayed successfully!")

            case "5":
                col = input("Enter column name for Histogram: ")
                plt.figure()
                plt.hist(self.data[col], bins=10)
                plt.xlabel(col)
                plt.ylabel("Frequency")
                plt.title(f"Histogram of {col}")
                print("Generating histogram...")
                plt.show()
                print("Histogram displayed successfully!")

            case "6":
                x = input("Enter x-axis column name: ")
                y_cols = input("Enter y-axis column names (comma separated): ")
                y_cols = [c.strip() for c in y_cols.split(",")]
                plt.figure()
                plt.stackplot(self.data[x], *[self.data[c] for c in y_cols], labels=y_cols)
                plt.xlabel(x)
                plt.title("Stack Plot")
                plt.legend(loc="upper left")
                print("Generating stack plot...")
                plt.show()
                print("Stack plot displayed successfully!")

        

            case _:
                print("Invalid choice.")
                return

        self.last_plot = plt.gcf()

    def save_visualization(self):
        if self.last_plot is None:
            print("No visualization available to save. Generate one first (Option 6).")
            return

        file_name = input("Enter file name to save the plot (e.g., scatter_plot.png): ")
        try:
            self.last_plot.savefig(file_name)
            print(f"Visualization saved as {file_name} successfully!")
        except Exception as e:
            print(f"Error saving visualization: {e}")


# ----------------------------------------------------------------------
# Menu-driven User Interface
# ----------------------------------------------------------------------
def main():
    analyzer = SalesDataAnalyzer()

    while True:
        print("\n========== Data Analysis & Visualization Program ==========")
        print("Please select an option:")
        print("1. Load Dataset")
        print("2. Explore Data")
        print("3. Perform DataFrame Operations")
        print("4. Handle Missing Data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save Visualization")
        print("8. Exit")
        print("=============================================================")
        choice = input("\nEnter your choice: ")

        match choice:
            case "1":
                print("\n== Load Dataset ==")
                file_path = input("Enter the path of the dataset (CSV file): ")
                analyzer.load_data(file_path)
            case "2":
                analyzer.explore_data()
            case "3":
                analyzer.perform_dataframe_operations()
            case "4":
                analyzer.clean_data()
            case "5":
                analyzer.statistical_analysis()
            case "6":
                analyzer.visualize_data()
            case "7":
                analyzer.save_visualization()
            case "8":
                print("\nExiting the program. Goodbye!")
                break
            case _:
                print("Invalid choice. Please select a valid option (1-8).")


if __name__ == "__main__":
    main()