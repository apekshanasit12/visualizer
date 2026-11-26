# Pandas Analyzer & Data Visualization - beginner level
#
# Install the libraries first:
#     pip install pandas matplotlib seaborn
# Run with:
#     python sales_data_analyzer.py
# (You can also paste the code into a Jupyter Notebook cell and run it.)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:
    """One class that holds the sales data and all the operations."""

    # ---------- Constructor and destructor ----------
    def __init__(self):
        self.data = None        # will hold the Pandas DataFrame
        self.figure = None      # remembers the last plot so we can save it

    def __del__(self):
        self.data = None        # simple cleanup

    # ---------- Helper methods ----------
    def ask_column(self, message, numeric=False):
        """Ask for a column name and check that it exists."""
        name = input(message)
        if name not in self.data.columns:
            print("Column not found. Available columns:", list(self.data.columns))
            return None
        if numeric and not pd.api.types.is_numeric_dtype(self.data[name]):
            print("This column must contain numbers.")
            return None
        return name

    # ---------- Load data ----------
    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print("File not found. Please check the path and try again.")
        except Exception as error:
            print("Could not load the file:", error)

    # ---------- Explore data ----------
    def explore_data(self, choice):
        print()
        if choice == "1":
            print(self.data.head())
        elif choice == "2":
            print(self.data.tail())
        elif choice == "3":
            print(list(self.data.columns))
        elif choice == "4":
            print(self.data.dtypes)
        elif choice == "5":
            self.data.info()
        else:
            print("Invalid choice.")

    # ---------- Clean data (missing values) ----------
    def clean_data(self, choice):
        print()
        missing_rows = self.data[self.data.isnull().any(axis=1)]
        if choice == "1":
            if missing_rows.empty:
                print("No missing values found in the dataset!")
            else:
                print(missing_rows)
        elif choice == "2":
            self.data = self.data.fillna(self.data.mean(numeric_only=True))
            print("Missing numeric values filled with the column mean.")
        elif choice == "3":
            before = len(self.data)
            self.data = self.data.dropna()
            print(f"Dropped {before - len(self.data)} row(s) with missing values.")
        elif choice == "4":
            value = input("Enter the value to use: ")
            self.data = self.data.fillna(value)
            print(f"Missing values replaced with {value}.")
        elif choice == "5":
            column = self.ask_column("Enter the column name to convert: ")
            if column:
                new_type = input("Convert to (int / float / str): ")
                self.data[column] = self.data[column].astype(new_type)
                print(f"{column} converted to {new_type}.")
        else:
            print("Invalid choice.")

    # ---------- DataFrame operations ----------
    def numpy_demo(self):
        column = self.ask_column("\nEnter a numeric column name: ", numeric=True)
        if column:
            array = self.data[column].to_numpy()       # DataFrame column -> NumPy array
            print("\nNumPy array:", array)
            print("Index 0 (first element):", array[0])
            print("Index -1 (last element):", array[-1])
            print("Slice [0:3] (first three):", array[0:3])
            print("Slice [::2] (every 2nd element):", array[::2])

    def mathematical_operations(self):
        column = self.ask_column("\nEnter a numeric column name: ", numeric=True)
        if column is None:
            return
        symbol = input("Choose an operation (+, -, *, /): ")
        number = float(input("Enter a number: "))
        if symbol == "+":
            result = self.data[column] + number
        elif symbol == "-":
            result = self.data[column] - number
        elif symbol == "*":
            result = self.data[column] * number
        elif symbol == "/":
            if number == 0:
                print("Cannot divide by zero.")
                return
            result = self.data[column] / number
        else:
            print("Invalid operation.")
            return
        print(f"\n{column} {symbol} {number:g} (first 5 results):")
        print(result.head())

    def combine_data(self, other_dataframe, how, key=None):
        if how == "1":
            self.data = pd.concat([self.data, other_dataframe], ignore_index=True)
            print(f"\nConcat done. The dataset now has {len(self.data)} rows.")
        elif how == "2":
            print("\nMerge result:")
            print(pd.merge(self.data, other_dataframe, on=key).head(10))
        elif how == "3":
            print("\nJoin result:")
            print(self.data.join(other_dataframe.set_index(key), on=key).head(10))

    def split_data(self):
        column = self.ask_column("\nEnter the column to split by (example: Region): ")
        if column:
            for value, part in self.data.groupby(column):
                print(f"\n--- {column} = {value} ({len(part)} rows) ---")
                print(part)

    def search_sort_filter(self, choice):
        if choice == "1":
            column = self.ask_column("\nEnter the column to search in: ")
            if column:
                text = input("Enter the value to search: ")
                found = self.data[self.data[column].astype(str).str.contains(text, case=False)]
                print()
                print(found if not found.empty else "No matching records found.")
        elif choice == "2":
            column = self.ask_column("\nEnter the column to sort by: ")
            if column:
                order = input("Ascending or descending? (a/d): ")
                print()
                print(self.data.sort_values(by=column, ascending=(order != "d")))
        elif choice == "3":
            column = self.ask_column("\nEnter the column to filter on (example: Region or Year): ")
            if column is None:
                return
            if pd.api.types.is_numeric_dtype(self.data[column]):
                symbol = input("Condition (>, <, >=, <=, ==): ")
                number = float(input("Enter the number: "))
                if symbol == ">":
                    result = self.data[self.data[column] > number]
                elif symbol == "<":
                    result = self.data[self.data[column] < number]
                elif symbol == ">=":
                    result = self.data[self.data[column] >= number]
                elif symbol == "<=":
                    result = self.data[self.data[column] <= number]
                else:
                    result = self.data[self.data[column] == number]
            else:
                value = input("Enter the exact value (example: North): ")
                result = self.data[self.data[column] == value]
            print()
            print(result if not result.empty else "No matching records found.")

    def aggregate_functions(self):
        column = self.ask_column("\nEnter a numeric column name: ", numeric=True)
        if column:
            print(f"\nSum:   {self.data[column].sum()}")
            print(f"Mean:  {self.data[column].mean():.2f}")
            print(f"Count: {self.data[column].count()}")
            print(f"Min:   {self.data[column].min()}")
            print(f"Max:   {self.data[column].max()}")

    def create_pivot_table(self):
        row = self.ask_column("\nEnter the column for rows (example: Region): ")
        if row is None:
            return
        values = self.ask_column("Enter the numeric column to summarize (example: Sales): ", numeric=True)
        if values is None:
            return
        function = input("Function (sum / mean / count): ")
        table = pd.pivot_table(self.data, index=row, values=values, aggfunc=function)
        print()
        print(table)

    def reindex_labels(self):
        print("\n1. Set a column as the index")
        print("2. Reset the index")
        print("3. Rename a column")
        print("4. Re-index in reverse order")
        choice = input("Enter your choice: ")
        if choice == "1":
            column = self.ask_column("Enter the column to use as index (example: SalesID): ")
            if column:
                self.data = self.data.set_index(column)
                print(self.data.head())
        elif choice == "2":
            self.data = self.data.reset_index()
            print(self.data.head())
        elif choice == "3":
            old = self.ask_column("Enter the current column name: ")
            if old:
                new = input("Enter the new column name: ")
                self.data = self.data.rename(columns={old: new})
                print("Columns are now:", list(self.data.columns))
        elif choice == "4":
            print(self.data.reindex(self.data.index[::-1]).head())
        else:
            print("Invalid choice.")

    def group_and_transform(self):
        group = self.ask_column("\nEnter the column to group by (example: Region): ")
        if group is None:
            return
        value = self.ask_column("Enter the numeric column (example: Sales): ", numeric=True)
        if value is None:
            return
        print(f"\nTotal {value} per {group} (groupby):")
        print(self.data.groupby(group)[value].sum())
        new_name = f"{value}_{group}_avg"
        self.data[new_name] = self.data.groupby(group)[value].transform("mean")
        print(f"\nNew column '{new_name}' added using transform():")
        print(self.data[[group, value, new_name]].head())

    # ---------- Statistics ----------
    def statistical_analysis(self, choice):
        print()
        if choice == "1":
            print(self.data.describe())
        elif choice == "2":
            print(self.data.std(numeric_only=True))
        elif choice == "3":
            print(self.data.var(numeric_only=True))
        elif choice == "4":
            percent = float(input("Enter the percentile (0-100): "))
            if 0 <= percent <= 100:
                print(self.data.quantile(percent / 100, numeric_only=True))
            else:
                print("Percentile must be between 0 and 100.")
        else:
            print("Invalid choice.")

    # ---------- Visualization ----------
    def visualize_data(self, choice):
        plt.close("all")
        sns.set_style("whitegrid")

        if choice == "1":
            print("\n== Bar Plot ==")
            x = self.ask_column("Enter x-axis column name: ")
            y = self.ask_column("Enter y-axis column name: ", numeric=True)
            if x is None or y is None:
                return
            print("Generating bar plot...")
            totals = self.data.groupby(x)[y].sum()
            plt.figure(figsize=(8, 5))
            plt.bar(totals.index.astype(str), totals.values, color="steelblue", label=f"Total {y}")
            plt.xlabel(x)
            plt.ylabel(y)
            plt.title(f"{y} by {x}")
            plt.legend()
            name = "Bar plot"

        elif choice == "2":
            print("\n== Line Plot ==")
            x = self.ask_column("Enter x-axis column name: ")
            y = self.ask_column("Enter y-axis column name: ", numeric=True)
            if x is None or y is None:
                return
            print("Generating line plot...")
            totals = self.data.groupby(x)[y].sum()
            plt.figure(figsize=(8, 5))
            plt.plot(totals.index, totals.values, marker="o", color="green", label=f"Total {y}")
            plt.xlabel(x)
            plt.ylabel(y)
            plt.title(f"{y} over {x}")
            plt.legend()
            name = "Line plot"

        elif choice == "3":
            print("\n== Scatter Plot ==")
            x = self.ask_column("Enter x-axis column name: ", numeric=True)
            y = self.ask_column("Enter y-axis column name: ", numeric=True)
            if x is None or y is None:
                return
            print("Generating scatter plot...")
            plt.figure(figsize=(8, 5))
            plt.scatter(self.data[x], self.data[y], color="red", label=f"{x} vs {y}")
            plt.xlabel(x)
            plt.ylabel(y)
            plt.title(f"{x} vs {y}")
            plt.legend()
            name = "Scatter plot"

        elif choice == "4":
            print("\n== Pie Chart ==")
            labels = self.ask_column("Enter the label column (example: Product): ")
            values = self.ask_column("Enter the value column (example: Sales): ", numeric=True)
            if labels is None or values is None:
                return
            print("Generating pie chart...")
            totals = self.data.groupby(labels)[values].sum()
            plt.figure(figsize=(7, 7))
            plt.pie(totals.values, labels=totals.index, autopct="%1.1f%%")
            plt.title(f"Share of {values} by {labels}")
            plt.legend(totals.index, loc="upper right")
            name = "Pie chart"

        elif choice == "5":
            print("\n== Histogram ==")
            column = self.ask_column("Enter the column name: ", numeric=True)
            if column is None:
                return
            bins = int(input("Enter the number of bins (example: 5): "))
            print("Generating histogram...")
            plt.figure(figsize=(8, 5))
            plt.hist(self.data[column], bins=bins, color="orange", edgecolor="black", label=column)
            plt.xlabel(column)
            plt.ylabel("Frequency")
            plt.title(f"Distribution of {column}")
            plt.legend()
            name = "Histogram"

        elif choice == "6":
            print("\n== Stack Plot ==")
            x = self.ask_column("Enter x-axis column name (example: Year): ")
            group = self.ask_column("Enter the column to stack (example: Region): ")
            value = self.ask_column("Enter the value column (example: Sales): ", numeric=True)
            if x is None or group is None or value is None:
                return
            print("Generating stack plot...")
            table = pd.pivot_table(self.data, index=x, columns=group, values=value,
                                   aggfunc="sum", fill_value=0)
            plt.figure(figsize=(8, 5))
            plt.stackplot(table.index, table.T.values, labels=table.columns)
            plt.xlabel(x)
            plt.ylabel(value)
            plt.title(f"{value} by {group} over {x}")
            plt.legend(loc="upper left")
            name = "Stack plot"

        elif choice == "7":
            print("\n== Heatmap (Seaborn) ==")
            print("Generating heatmap...")
            numbers_only = self.data.select_dtypes(include="number")
            plt.figure(figsize=(7, 5))
            sns.heatmap(numbers_only.corr(), annot=True, cmap="coolwarm")
            plt.title("Correlation Heatmap")
            name = "Heatmap"

        elif choice == "8":
            print("\n== Box Plot (Seaborn) ==")
            x = self.ask_column("Enter the category column (example: Region): ")
            y = self.ask_column("Enter the numeric column (example: Sales): ", numeric=True)
            if x is None or y is None:
                return
            print("Generating box plot...")
            plt.figure(figsize=(8, 5))
            sns.boxplot(x=x, y=y, data=self.data, palette="Set2", hue=x, legend=False)
            plt.title(f"{y} by {x}")
            name = "Box plot"

        elif choice == "9":
            print("\n== Subplots (4 plots in one figure) ==")
            needed = ["Product", "Region", "Sales", "Year"]
            if not all(col in self.data.columns for col in needed):
                print("This option needs the columns:", needed)
                return
            print("Generating subplots...")
            fig, axes = plt.subplots(2, 2, figsize=(12, 9))
            by_region = self.data.groupby("Region")["Sales"].sum()
            axes[0, 0].bar(by_region.index, by_region.values, color="steelblue", label="Sales")
            axes[0, 0].set_title("Sales by Region")
            axes[0, 0].legend()
            by_year = self.data.groupby("Year")["Sales"].sum()
            axes[0, 1].plot(by_year.index, by_year.values, marker="o", color="green", label="Sales")
            axes[0, 1].set_title("Sales by Year")
            axes[0, 1].legend()
            axes[1, 0].hist(self.data["Sales"], bins=5, color="orange", edgecolor="black", label="Sales")
            axes[1, 0].set_title("Sales Distribution")
            axes[1, 0].legend()
            by_product = self.data.groupby("Product")["Sales"].sum()
            axes[1, 1].pie(by_product.values, labels=by_product.index, autopct="%1.1f%%")
            axes[1, 1].set_title("Sales Share by Product")
            plt.tight_layout()
            name = "Subplots"

        else:
            print("Invalid choice.")
            return

        self.figure = plt.gcf()      # remember this plot for 'Save Visualization'
        plt.show()
        print(f"{name} displayed successfully!")

    def save_visualization(self, file_name):
        if self.figure is None:
            print("No plot to save yet. Create a plot first (option 6).")
        else:
            self.figure.savefig(file_name, dpi=150, bbox_inches="tight")
            print(f"Visualization saved as {file_name} successfully!")

    # ---------- Conclusion / export ----------
    def export_data(self, file_name):
        self.data.to_csv(file_name, index=False)
        print(f"Data exported as {file_name} successfully!")


# ======================================================================
# MENUS (user interface)
# ======================================================================
def main_menu():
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
    print("=" * 59)
    return input("\nEnter your choice: ")


def operations_menu(analyzer):
    print("\n== Perform DataFrame Operations ==")
    print("1. Convert a column to a NumPy array (indexing and slicing)")
    print("2. Mathematical operations")
    print("3. Combine DataFrames (concat / merge / join)")
    print("4. Split DataFrame by a column")
    print("5. Search, sort or filter")
    print("6. Aggregate functions (sum, mean, count)")
    print("7. Create a pivot table")
    print("8. Re-index and rename labels")
    print("9. Groupby and transform")
    print("10. Export current data to CSV")
    choice = input("Enter your choice: ")

    if choice == "1":
        analyzer.numpy_demo()
    elif choice == "2":
        analyzer.mathematical_operations()
    elif choice == "3":
        print("\n1. Concat (add rows)  2. Merge  3. Join")
        how = input("Enter your choice: ")
        path = input("Enter the path of the other CSV file: ")
        other = pd.read_csv(path)
        key = None
        if how in ("2", "3"):
            key = input("Enter the common column name (example: Product): ")
        analyzer.combine_data(other, how, key)
    elif choice == "4":
        analyzer.split_data()
    elif choice == "5":
        print("\n1. Search  2. Sort  3. Filter")
        analyzer.search_sort_filter(input("Enter your choice: "))
    elif choice == "6":
        analyzer.aggregate_functions()
    elif choice == "7":
        analyzer.create_pivot_table()
    elif choice == "8":
        analyzer.reindex_labels()
    elif choice == "9":
        analyzer.group_and_transform()
    elif choice == "10":
        analyzer.export_data(input("Enter the file name (example: result.csv): "))
    else:
        print("Invalid choice.")


def main():
    analyzer = SalesDataAnalyzer()

    while True:
        choice = main_menu()

        if choice == "8":
            print("\nExiting the program. Goodbye!")
            break

        if choice not in ("1", "2", "3", "4", "5", "6", "7"):
            print("\nPlease choose a number from 1 to 8.")
            continue

        if choice != "1" and analyzer.data is None:
            print("\nPlease load a dataset first (option 1).")
            continue

        try:
            if choice == "1":
                print("\n== Load Dataset ==")
                path = input("Enter the path of the dataset (CSV file): ")
                analyzer.load_data(path)

            elif choice == "2":
                print("\n== Explore Data ==")
                print("1. Display the first 5 rows")
                print("2. Display the last 5 rows")
                print("3. Display column names")
                print("4. Display data types")
                print("5. Display basic info")
                analyzer.explore_data(input("Enter your choice: "))

            elif choice == "3":
                operations_menu(analyzer)

            elif choice == "4":
                print("\n== Handle Missing Data ==")
                print("1. Display rows with missing values")
                print("2. Fill missing values with mean")
                print("3. Drop rows with missing values")
                print("4. Replace missing values with a specific value")
                print("5. Convert a column's data type")
                analyzer.clean_data(input("Enter your choice: "))

            elif choice == "5":
                print("\n== Descriptive Statistics ==")
                print("1. Describe (summary)")
                print("2. Standard deviation")
                print("3. Variance")
                print("4. Percentile (quantile)")
                analyzer.statistical_analysis(input("Enter your choice: "))

            elif choice == "6":
                print("\n== Data Visualization ==")
                print("1. Bar Plot")
                print("2. Line Plot")
                print("3. Scatter Plot")
                print("4. Pie Chart")
                print("5. Histogram")
                print("6. Stack Plot")
                print("7. Heatmap (Seaborn)")
                print("8. Box Plot (Seaborn)")
                print("9. Subplots (4 plots in one figure)")
                analyzer.visualize_data(input("Enter your choice: "))

            elif choice == "7":
                print("\n== Save Visualization ==")
                name = input("Enter file name to save the plot (e.g., scatter_plot.png): ")
                analyzer.save_visualization(name)

        except Exception as error:
            # Catches wrong input such as letters instead of numbers
            print("\nSomething went wrong:", error)
            print("Please check your input and try again.")


main()
