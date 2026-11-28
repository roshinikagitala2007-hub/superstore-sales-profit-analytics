# superstore-sales-profit-analytics

Project Overview

Superstore Sales,Profit and Discount Analytics App is a data anlaytics project developed using python and streamlit
The project analyzes retail sales, profit, profit margins and discount performance using the Superstore dataset. It also uses Linear Regression to study the relationship between discounts and profit.

Objectives:

- Analyze total sales and profit.
- Calculate profit margins.
- Analyze sales by category and region.
- Create discount tiers and compare their performance.
- Study the relationship between discount and profit using Linear Regression.
- Develop an interactive retail analytics dashboard.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Git and GitHub

Project Structure

superstore-sales-profit-analytics/
│
├── dataset/
│   ├── Sample - Superstore.csv
│   └── sample_superstore_cleaned.csv
│
├── analysis/
│   ├── sales_analysis.py
│   ├── regression.py
│   └── regression_result.png
│
├── visualizations/
│   └── charts.py
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
├── README.md
└── .gitignore

Project Modules

1. Data Cleaning

- Remove duplicate records.
- Handle missing values.
- Convert columns into appropriate data types.
- Save the cleaned dataset.

2. Sales Analysis

- Calculate total sales and profit.
- Analyze category-wise sales.
- Calculate regional sales and profit margins.

3. Discount Analysis

- Create discount tiers.
- Compare sales, profit and quantity across discount tiers.

4. Data Visualization

- Univariate analysis.
- Bivariate analysis.
- Multivariate analysis.
- Correlation heatmap.

5. Regression Analysis

- Apply Simple Linear Regression.
- Study the relationship between discount and profit.
- Evaluate the model using MAE, MSE and R² score.

6. Dashboard Development

- Interactive date, category and region filters.
- KPI cards.
- Monthly sales and profit chart.
- Category-wise sales chart.
- Weekly sales chart.
- Regional sales summary.
- Discount analysis.

How to Run the Project

1. Clone the repository:

git clone https://github.com/roshinikagitala2007-hub/superstore-sales-profit-analytics.git

2. Open the project folder:

cd superstore-sales-profit-analytics

3. Install dependencies:

pip install -r requirements.txt

4. Run the dashboard:

streamlit run dashboard/app.py

Dashboard Deployment

Deployment link: https://superstore-sales-profit-analytics-bqdsmvskprnsbhvmscqusr.streamlit.app/

Conclusion

This project provides insights into retail sales, profitability and discount performance. It combines data cleaning, exploratory data analysis, visualization, regression modeling and interactive dashboard development to support data-driven business decisions.
