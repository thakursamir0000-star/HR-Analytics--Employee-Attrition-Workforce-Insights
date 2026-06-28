# HR Analytics - Employee Attrition & Workforce Insights

A comprehensive HR analytics project analyzing employee attrition using the IBM HR Analytics dataset. Includes data cleaning, feature engineering, exploratory data analysis, PostgreSQL/SQL queries, and Power BI-ready exports.

## Project Structure

```
HR Analytics Employee Attrition & Workforce Insights/
├── data/
│   ├── raw/                    # Raw dataset
│   └── processed/              # Cleaned & enhanced datasets
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   └── 04_eda.ipynb
├── src/
│   ├── generate_data.py        # Dataset generator
│   ├── data_cleaning.py        # Data cleaning pipeline
│   ├── feature_engineering.py  # Feature engineering
│   ├── eda.py                  # EDA visualizations
│   ├── generate_report.py      # Business report (PDF)
│   ├── notebook_generator.py   # Notebook export helper
│   └── export_powerbi.py       # Power BI CSV exports
├── sql/
│   ├── create_tables.sql       # PostgreSQL schema
│   ├── import_data.sql         # Data import
│   ├── business_queries.sql    # 50+ business queries
│   └── views.sql               # Database views
├── exports/                    # Power BI-ready CSVs
├── reports/                    # Charts & PDF report
├── hr_analytics.pbix           # Power BI dashboard
├── requirements.txt
└── README.md
```

## Pipeline

1. **Data Generation** - Synthetic IBM HR dataset (1470 employees, 35 features)
2. **Data Cleaning** - Remove duplicates, standardize columns, type conversion
3. **Feature Engineering** - Salary bands, age groups, experience levels
4. **EDA** - 20+ visualizations with business insights
5. **SQL** - 50+ queries covering basic to advanced (CTEs, window functions, views)
6. **Power BI** - Summary CSVs for dashboard building

## Run

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/data_cleaning.py
python src/feature_engineering.py
python src/eda.py
python src/export_powerbi.py
python src/generate_report.py
```
