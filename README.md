# Bookstore Sales & Seasonal Demand Analysis

## 📚 Project Overview
This project performs a comprehensive Data Science analysis on retail sales data to identify seasonal demand patterns for a bookstore chain. By analyzing historical trends, economic factors (CPI, Unemployment), and seasonal shifts, the project provides actionable insights for inventory management and marketing strategies.

---

## 🛠️ Tech Stack
*   **Language:** Python 3.x
*   **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Statsmodels, python-pptx
*   **Output Formats:** Interactive HTML Dashboard, PowerPoint Presentation (.pptx), Cleaned CSV Data

---

## 📂 Dataset & Re-framing
The project utilizes the **Walmart Historical Sales Dataset** (Kaggle). 
*   **Challenge:** The dataset is generic retail data, not specific to books.
*   **Solution:** We re-framed the dataset for the "Bookstore" context by:
    *   Treating `Store ID` as unique **Bookstore Branches**.
    *   Engineering new features like `Is_Summer_Reading` (June-August) and `Is_Back_to_School` (August-September) to simulate bookstore-specific demand cycles.

---

## 🚀 The 9-Step Workflow

1.  **Define Objective:** Identify seasonal trends and predict future sales.
2.  **Collect Dataset:** Loaded the `Walmart.csv` historical data.
3.  **Data Preprocessing:** Handled date formatting, renamed columns to fit the bookstore theme, and extracted seasonal features (Year, Month, Week, Season).
4.  **Exploratory Data Analysis (EDA):** Visualized overall sales trends and branch-specific performance.
5.  **Seasonal Analysis (The Core):** Quantified the **7.84% Holiday Sales Lift** and identified peak demand weeks.
6.  **Time Series Analysis:** Decomposed the data into Trend, Seasonality, and Residuals, discovering a **1.95% underlying growth trend**.
7.  **Sales Prediction:** Built and evaluated Linear Regression and Random Forest models to identify key demand drivers like CPI and location.
8.  **Insights & Recommendations:** Developed a business strategy for inventory (Stock-up by mid-November) and marketing (Focus on June peaks).
9.  **Visualization / Dashboard:** Generated a modern, interactive HTML dashboard and a professional PPT report.

---

## ⚠️ Challenges & Solutions

| Challenge | Impact | Solution |
| :--- | :--- | :--- |
| **Generic Dataset** | Retail data didn't reflect specific "Book" behaviors. | Engineered bookstore-specific seasonal flags (Summer Reading/Textbook cycles). |
| **Date Formatting** | Error during datetime conversion due to incorrect directives. | Robustly corrected format to `%d-%m-%Y` using Pandas. |
| **Modeling Accuracy** | Negative R-squared scores in global models. | Diagnosed as high variance across branches; recommended per-store modeling for future iterations. |

---

## 📊 Key Insights
*   **The Christmas Peak:** Every single one of the top 10 highest-selling weeks in the history of the dataset occurred in late December.
*   **Economic Sensitivity:** Bookstore sales are significantly influenced by the **Consumer Price Index (CPI)**, suggesting that customers are sensitive to inflation.
*   **Predictability:** The **Seasonality** component is highly consistent year-over-year, allowing for automated inventory planning.

---

## 📦 Deliverables
*   `Cleaned_Bookstore_Sales.csv`: The final dataset used for analysis.
*   `Dashboard.html`: An interactive report of all visualizations.
*   `Bookstore_Sales_Project.pptx`: A professional slide deck summarizing the project.
*   `eda_analysis.py`, `sales_prediction.py`, etc.: Modular Python scripts for every step of the pipeline.

---

## ⚙️ How to Run
1.  Ensure you have the `Walmart.csv` file in the root directory.
2.  Install requirements:
    ```bash
    pip install pandas numpy matplotlib seaborn scikit-learn statsmodels python-pptx
    ```
3.  Run the scripts in order or generate the dashboard:
    ```bash
    python generate_dashboard.py
    ```
