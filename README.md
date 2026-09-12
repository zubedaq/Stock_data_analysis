# 📦 Stock Data Analysis

A Python-based **Stock/Inventory Data Analysis project** that analyzes product stock levels across different store locations. The project uses **Pandas** to process inventory data and applies simple business logic to identify low-stock and out-of-stock products.

## 📌 Project Overview

This project demonstrates how Python and Pandas can be used to analyze inventory data and generate useful business insights.

The dataset contains information such as:

* Area / Location
* Store ID
* Product
* Stock Status
* Stock Count
* Price

The project calculates **Days of Inventory (DOI)** and generates stock alerts based on available inventory.

## 🎯 Objectives

* Analyze inventory levels across different stores
* Calculate Days of Inventory (DOI)
* Identify low-stock products
* Identify out-of-stock products
* Generate area-wise stock summaries
* Export processed data into a CSV file

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **Matplotlib**
* **Jupyter Notebook**

## 📊 Key Features

### 1. Inventory Data Analysis

The project creates a structured DataFrame containing product and store-level inventory information.

### 2. Days of Inventory (DOI)

Days of Inventory is calculated using:

```text
DOI = Stock Count / Average Daily Sales
```

An average daily sales value of 10 units is used in the project.

### 3. Stock Alert System

A custom function classifies inventory based on stock availability:

| Condition       | Alert        |
| --------------- | ------------ |
| Stock Count = 0 | Out of Stock |
| DOI < 3         | Low Stock    |
| DOI ≥ 3         | OK           |

This helps identify products that may require inventory attention.

### 4. Business Summary

The project includes a function that generates an area-wise summary containing:

* Number of out-of-stock products
* Number of low-stock products

### 5. Processed Data Export

The final processed DataFrame is exported as:

```text
processed_stock_data.csv
```

## 📁 Project Structure

```text
Stock_data_analysis/
│
├── stock_data_analysis.ipynb
├── processed_stock_data.csv
└── README.md
```

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/zubedaq/Stock_data_analysis.git
```

### 2. Open the project

Open `stock_data_analysis.ipynb` using Jupyter Notebook, JupyterLab, Google Colab, or VS Code.

### 3. Install required libraries

```bash
pip install pandas matplotlib
```

### 4. Run the notebook

Run the notebook cells from top to bottom to perform the analysis and generate the processed dataset.

## 📈 Sample Business Logic

For example, if a store has:

```text
Stock Count = 15
Average Daily Sales = 10
```

Then:

```text
DOI = 15 / 10 = 1.5 days
```

Since DOI is below 3 days, the product is classified as **Low Stock**.

## 💡 Key Learning Outcomes

Through this project, I practiced:

* DataFrame creation using Pandas
* Data manipulation
* Creating calculated columns
* Applying conditional logic
* Writing custom Python functions
* Filtering data
* Generating business summaries
* Exporting processed data to CSV

## 🔮 Future Improvements

The project can be extended by adding:

* Interactive dashboards using **Power BI or Tableau**
* Real-world inventory datasets
* Automatic stock replenishment recommendations
* Historical inventory trend analysis
* Data visualization and KPI dashboards
* Automated alerts for critical stock levels

## 👩‍💻 Author

**Zubaida Qureshi**

B.Sc. Data Science Student

GitHub: [@zubedaq](https://github.com/zubedaq)

---

⭐ If you find this project useful, feel free to explore the repository.
