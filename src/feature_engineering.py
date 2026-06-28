import pandas as pd
import numpy as np

df = pd.read_csv('data/processed/hr_employee_attrition_cleaned.csv')

salary_bins = [0, 3000, 5000, 7500, 10000, 20000]
salary_labels = ['Very Low', 'Low', 'Medium', 'High', 'Very High']
df['salary_band'] = pd.cut(df['monthly_income'], bins=salary_bins, labels=salary_labels)

age_bins = [0, 25, 35, 45, 55, 100]
age_labels = ['18-25', '26-35', '36-45', '46-55', '55+']
df['age_group'] = pd.cut(df['age'], bins=age_bins, labels=age_labels)

exp_bins = [0, 5, 10, 15, 25, 50]
exp_labels = ['Entry', 'Junior', 'Mid', 'Senior', 'Expert']
df['experience_level'] = pd.cut(df['total_working_years'], bins=exp_bins, labels=exp_labels)

df['income_per_working_year'] = np.where(
    df['total_working_years'] > 0,
    df['monthly_income'] / df['total_working_years'],
    0
)

years_bins = [0, 2, 5, 10, 20, 50]
years_labels = ['0-2', '3-5', '6-10', '11-20', '20+']
df['years_category'] = pd.cut(df['years_at_company'], bins=years_bins, labels=years_labels)

df.to_csv('data/processed/hr_employee_attrition_enhanced.csv', index=False)
print("Feature engineering complete.")
print(f"New features: salary_band, age_group, experience_level, income_per_working_year, years_category")
