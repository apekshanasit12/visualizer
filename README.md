
# 📈 Pandas Analyzer & Data Visualization

## 📌 Project Overview
The **Pandas Analyzer & Data Visualization** project is a Python-based, menu-driven application for **Sales Data Analysis and Visualization**. It loads a sales dataset from a **CSV file**, lets the user explore and clean the data, perform operations and statistics, and create plots that can be saved as image files.

The project uses **Pandas** for data manipulation and analysis, and **Matplotlib** and **Seaborn** for data visualization. All the functionality is wrapped inside one class called **`SalesDataAnalyzer`**, and the project is developed and documented in **Jupyter Notebook**.

---

## 🎯 Objectives
- Handle a real-world style sales dataset (CSV format) using Pandas
- Perform data exploration, cleaning, manipulation and analysis
- Create clear visualizations that support business decisions
- Apply Object-Oriented Programming (OOP) principles in a practical project
- Provide a simple menu-driven interface with an exit option

---

## 🛠️ Features
- 📂 Load a sales dataset from a CSV file, with exception handling
- 🔎 Explore data: first 5 rows, last 5 rows, column names, data types and basic info
- 🧹 Handle missing data: display, fill with mean, drop, or replace with a specific value
- 🔄 Convert DataFrame columns to NumPy arrays and use indexing and slicing
- ➕ Element-wise mathematical operations on sales data
- 🔗 Combine DataFrames using `concat`, `merge` or `join`
- ✂️ Split DataFrames by region, product or other criteria
- 🔍 Search, sort and filter sales records
- 📊 Aggregate functions: `sum()`, `mean()`, `count()`
- 📉 Statistics: `describe()`, `std()`, `var()`, `quantile()` (percentiles)
- 🧮 Pivot tables, re-indexing, label changes, `groupby()` and `transform()`
- 🎨 Matplotlib plots: Bar, Line, Scatter, Pie, Histogram and Stack Plot with titles, legends and subplots
- 🌡️ Seaborn plots: heatmap, box plot and more, with Seaborn styling
- 💾 Save visualizations as PNG or JPEG files
- 🚪 Friendly exit message

---

## 📂 Data Used
A sales dataset in **CSV format**. You can use a public dataset (for example, a Sales Dataset from Kaggle) or create a **synthetic dataset**. Example columns:
- **SalesID** (Integer)
- **Product** (String)
- **Region** (String)
- **Sales** (Integer / Float)
- **Year** (Integer)
- Optional: **Date**, **Profit**

---

## 🧠 Concepts Used

### ✅ Pandas
- DataFrames, `read_csv()`, `head()`, `tail()`, `info()`, `describe()`
- Missing data: `isnull()`, `fillna()`, `dropna()`
- Data type conversion: `astype()`
- `concat()`, `merge()`, `join()`
- Searching, sorting and filtering: `sort_values()`, boolean conditions
- `sum()`, `mean()`, `count()`, `std()`, `var()`, `quantile()`
- `pivot_table()`, `reindex()`, `rename()`, `groupby()`, `transform()`

### ✅ NumPy
- Converting DataFrame columns to arrays
- Indexing and slicing arrays
- Element-wise mathematical operations

### ✅ Matplotlib and Seaborn
- Bar, line, scatter, pie, histogram and stack plots
- Titles, labels, legends and subplots
- `savefig()` to save images
- Heatmaps, box plots and Seaborn style settings

### ✅ Object-Oriented Programming
- Class and object, constructor `__init__` and destructor `__del__`
- Encapsulation of data and methods inside `SalesDataAnalyzer`
- Inheritance with `super()` and method overriding (optional)
- Operator overloading (optional)

### ✅ Python Fundamentals
- `input()` and `print()`, loops and conditions for the menu
- Exception handling (`try` / `except`) for file loading and wrong input

---

## 🏗️ Class Structure

**Class:** `SalesDataAnalyzer`

**Attribute:**
- `self.data` – Pandas DataFrame that stores the sales data

**Methods:**

| Method | Purpose |
|---|---|
| `__init__` | Constructor to load data |
| `__del__` | Destructor to perform any cleanup if necessary |
| `load_data(file_path)` | Load data from a CSV file |
| `explore_data()` | Display basic information about the dataset |
| `clean_data()` | Handle missing values and perform data cleaning |
| `mathematical_operations()` | Perform mathematical operations on data |
| `combine_data(other_dataframe)` | Combine the current DataFrame with another |
| `split_data()` | Split the DataFrame into multiple DataFrames based on criteria |
| `search_sort_filter()` | Search, sort and filter functionality |
| `aggregate_functions()` | Apply aggregating functions like sum and mean |
| `statistical_analysis()` | Perform statistical computations |
| `create_pivot_table()` | Generate pivot tables for data summarization |
| `visualize_data()` | Create plots using Matplotlib and Seaborn |
| Helper methods | Extra methods as needed (for example, saving a plot) |

---

## 🧾 Program Structure

```
Pandas_Analyzer_Data_Visualization/
│
├── data/
│   └── sales_data.csv                # Sales dataset
├── sales_data_analyzer.ipynb         # Main Jupyter Notebook (SalesDataAnalyzer class + menu)
├── scatter_plot.png                  # Example saved visualization
└── README.md                         # Project documentation
```

---

## ▶️ How to Run the Program
1. Install **Python 3.x** on your system
2. Install the required libraries:
   ```
   pip install pandas matplotlib seaborn
   ```
3. Install Jupyter Notebook (if not installed):
   ```
   pip install notebook
   ```
4. Place your CSV file inside the `data` folder (for example, `data/sales_data.csv`)
5. Open terminal / command prompt and navigate to the project folder
6. Start Jupyter Notebook:
   ```
   jupyter notebook
   ```
7. Open `sales_data_analyzer.ipynb` and run all the cells
8. Follow the menu shown on the screen

---

## 🖥️ Sample Console Interaction

**Main menu**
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
===========================================================

Enter your choice: 1
```

**Load dataset**
```
== Load Dataset ==
Enter the path of the dataset (CSV file): data/sales_data.csv
Dataset loaded successfully!
```

**Explore data**
```
== Explore Data ==
1. Display the first 5 rows
2. Display the last 5 rows
3. Display column names
4. Display data types
5. Display basic info
Enter your choice: 1

   SalesID    Product      Region  Sales  Year
0      101  Product A       North    500  2022
1      102  Product B        East    600  2022
2      103  Product C  West Coast    700  2022
3      104  Product D       South    800  2022
4      105  Product E     Central    550  2022
```

**Handle missing data**
```
== Handle Missing Data ==
1. Display rows with missing values
2. Fill missing values with mean
3. Drop rows with missing values
4. Replace missing values with a specific value
Enter your choice: 1

No missing values found in the dataset!
```

**Data visualization (scatter plot)**
```
== Data Visualization ==
1. Bar Plot
2. Line Plot
3. Scatter Plot
4. Pie Chart
5. Histogram
6. Stack Plot
Enter your choice: 3

== Scatter Plot ==
Enter x-axis column name: Sales
Enter y-axis column name: Year
Generating scatter plot...
Scatter plot displayed successfully!
```

**Save visualization**
```
== Save Visualization ==
Enter file name to save the plot (e.g., scatter_plot.png): scatter_plot.png
Visualization saved as scatter_plot.png successfully!
```

**Exit**
```
Enter your choice: 8

Exiting the program. Goodbye!
```

---

## 🔐 Program Flow
1. **Initialization** – Create an object of the `SalesDataAnalyzer` class, load the sales data from a CSV file and handle any exceptions during file loading
2. **Data Exploration and Cleaning** – Explore the dataset using `head()`, `info()` and `describe()`, identify and handle missing data, and perform needed data type conversions
3. **Data Manipulation** – Perform mathematical operations on sales data, combine multiple DataFrames if more than one data source is given, and split data by region or product
4. **Data Analysis** – Search for specific records or patterns, sort and filter data based on user input, and apply aggregating and statistical functions to get insights
5. **Data Visualization** – Generate plots for sales trends, distributions and comparisons, customize them with titles, labels and legends, and save important plots to files for reporting
6. **Advanced Operations** – Create pivot tables, re-index and change labels for better representation, and use `groupby()` and `transform()` for complex aggregations
7. **Conclusion** – Summarize the findings and visualizations, offer options to export results or plots, and show a goodbye message when the user exits

---

## 📝 Assumptions
- The dataset is a **CSV file** with columns such as SalesID, Product, Region, Sales and Year (a synthetic dataset may be used if no public dataset is chosen)
- Python 3, Jupyter Notebook, Pandas, Matplotlib and Seaborn are installed before running
- The user must **load a dataset (option 1)** before using the other menu options
- Column names typed by the user must match the dataset exactly (they are case-sensitive)
- Plots need numeric columns where required (for example, scatter plot and histogram)
- "Perform DataFrame Operations" (option 3) includes math operations, combine, split, search, sort, filter, aggregates, pivot tables, re-indexing and `groupby()` / `transform()`
- Seaborn plots (heatmap, box plot) are available inside "Data Visualization" (option 6)
- Inheritance, operator overloading and `super()` are **optional** and are used only if the code extends the class
- Wrong input or a wrong file path shows an error message and the menu is displayed again
- Saved plots are stored in the project folder as PNG or JPEG files

---

## 🚀 Future Enhancements
- Export cleaned data and analysis results to CSV / Excel files
- Interactive dashboards using Plotly or Streamlit
- GUI version using **Tkinter** or **PyQt**
- Loading and comparing multiple datasets at once
- Sales forecasting using simple machine learning models

---

## 👨‍💻 Author
Python Developer | Apeksha

---

## 📄 License
This project is created for **educational purposes** and is free to use and modify.

---

✨ *Happy Coding!* ✨
