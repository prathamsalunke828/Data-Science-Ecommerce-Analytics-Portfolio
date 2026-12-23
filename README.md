# Data Science Skills Portfolio – E-Commerce Sales and Customer Analytics

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/) [![Pandas](https://img.shields.io/badge/Pandas-data%20analysis-150458)](https://pandas.pydata.org/) [![SQL](https://img.shields.io/badge/SQL-SQLite-003B57)](https://www.sqlite.org/) [![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A reproducible portfolio project that applies Python, Pandas, NumPy, Matplotlib, Seaborn, SQL, Jupyter, Git, and GitHub practices to the Online Retail II transaction dataset.

## Project overview

The project answers practical e-commerce questions: how sales change over time, which products and countries drive revenue, how customer activity varies, and how returns and cancellations affect the operating picture. It includes three portfolio projects, reusable source modules, notebooks, SQL queries, charts, and generated CSV outputs.

## Problem statement

An online retailer needs a reliable view of transaction performance. The raw workbook mixes sales, returns, cancellations, missing customer identifiers, and incomplete descriptions. The analysis cleans the fields without erasing operational signals, then turns the transactions into business metrics that a sales or operations team can use.

## Objectives

1. Build a reproducible Python cleaning and analysis pipeline.
2. Demonstrate practical data manipulation, statistics, visualization, and SQL.
3. Present business findings in a GitHub-ready project that is easy to explain in an interview.

## Dataset

The attached Online Retail II workbook contains both sheets, `Year 2009-2010` and `Year 2010-2011`, with 1,067,371 raw rows. The original workbook is kept unchanged at `data/raw/online_retail_II.xlsx` in the downloadable ZIP. The public dataset source is the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii).

The cleaning pipeline removed 12,133 exact duplicate rows after counting them. It retained 242,870 rows with missing customer IDs for product and country analysis. It retained cancellation and return records, then labels them with `IsCancellation` and `IsReturn`.

## Results from the full workbook

| Metric | Value |
|---|---:|
| Gross sales revenue | £20,913,891.47 |
| Sales orders | 41,938 |
| Sale units | 11,637,615 |
| Unique products in sales | 4,984 |
| Customers with an ID | 5,881 |
| Countries | 43 |
| Return rows | 3,457 |
| Cancellation orders | 8,292 |

The highest-revenue product in the generated sales summary is **REGENCY CAKESTAND 3 TIER** with £344,069.30. The highest-revenue country is **United Kingdom** with £17,814,055.93. These values are generated from `data/processed/` and can be reproduced with one command.

## Charts

![Monthly revenue](outputs/charts/monthly_revenue.png)

![Top products](outputs/charts/top_products.png)

![Country revenue](outputs/charts/country_revenue.png)

![Revenue distribution](outputs/charts/revenue_distribution.png)

![Revenue box plot](outputs/charts/revenue_boxplot.png)

![Correlation heatmap](outputs/charts/correlation_heatmap.png)

## Portfolio projects

### 1. E-commerce sales analysis

Located in `projects/ecommerce_sales_analysis/`. This project covers sales performance, monthly revenue, top products, country sales, customer summaries, returns, and cancellations. The notebook is `notebooks/01_ecommerce_sales_analysis.ipynb`, and the written report is `report.md`.

### 2. Python data analysis practice

Located in `projects/python_data_analysis/`. The exercises demonstrate Python fundamentals, Pandas filtering and aggregation, NumPy statistics, descriptive analysis, outlier-aware visualization, and exploratory analysis.

### 3. SQL business analysis

Located in `projects/sql_business_analysis/`. The SQLite database has `customers`, `products`, `orders`, and `order_items` tables. The SQL files demonstrate `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, joins, and business KPIs.

## Methodology

1. Load both Excel sheets with Pandas.
2. Standardize text, dates, numeric values, and customer IDs.
3. Create `Revenue = Quantity × Price`.
4. Label sales, returns, and cancellations rather than deleting them.
5. Remove exact duplicates after recording the duplicate count.
6. Generate reusable CSV summaries and charts.
7. Build a compact relational SQLite database for query practice.

## Repository structure

```text
projects/
├── ecommerce_sales_analysis/
├── python_data_analysis/
└── sql_business_analysis/
src/
├── data_cleaning.py
├── analysis.py
├── visualization.py
└── build_database.py
data/
├── raw/
└── processed/
outputs/
├── charts/
└── reports/
```

## Installation and usage

```bash
git clone <your-repository-url>
cd data-science-ecommerce-analytics-portfolio
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.analysis --input data/raw/online_retail_II.xlsx --output data/processed
python -c "import pandas as pd; from src.visualization import make_charts; make_charts(pd.read_pickle('data/processed/clean_transactions.pkl'), 'outputs/charts')"
python -m src.build_database --input data/raw/online_retail_II.xlsx --db projects/sql_business_analysis/database/online_retail.db
```

Open the notebooks with Jupyter:

```bash
jupyter notebook projects/ecommerce_sales_analysis/notebooks/01_ecommerce_sales_analysis.ipynb
```

## Skills demonstrated

Python programming, functions, type conversion, error handling, Pandas, NumPy, descriptive statistics, distribution analysis, correlation, outlier-aware plotting, Matplotlib, Seaborn, SQLite, joins, Git project structure, documentation, and reproducible relative paths.

## Business recommendations

- Track cancellations and returns as separate operational KPIs beside gross sales.
- Monitor the monthly revenue series for seasonal planning and inventory decisions.
- Prioritize high-revenue products and countries for stock availability and campaign planning.
- Improve customer-level targeting after addressing the missing customer-ID population.

## Future improvements

Add cohort retention, RFM segmentation, forecast models, a dashboard, automated tests, CI, and a larger normalized database with transaction-level return reconciliation.

## Reproducibility note

The ZIP includes the original workbook so the project can run immediately. The `.gitignore` excludes the raw workbook and generated SQLite database from normal Git commits because the repository should stay lightweight. If the workbook is not committed, download it from the UCI link above and place it at `data/raw/online_retail_II.xlsx`.

## License

Code is released under the MIT License. Dataset licensing and attribution follow the original UCI source.
