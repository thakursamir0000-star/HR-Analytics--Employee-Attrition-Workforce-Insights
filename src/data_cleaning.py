import pandas as pd
import numpy as np

df = pd.read_csv('data/raw/hr_employee_attrition_raw.csv')

print(f"Initial shape: {df.shape}")
print(f"Duplicates: {df.duplicated().sum()}")

df = df.drop_duplicates()

cols_map = {
    'Age': 'age',
    'Attrition': 'attrition',
    'BusinessTravel': 'business_travel',
    'DailyRate': 'daily_rate',
    'Department': 'department',
    'DistanceFromHome': 'distance_from_home',
    'Education': 'education',
    'EducationField': 'education_field',
    'EmployeeCount': 'employee_count',
    'EmployeeNumber': 'employee_number',
    'EnvironmentSatisfaction': 'environment_satisfaction',
    'Gender': 'gender',
    'HourlyRate': 'hourly_rate',
    'JobInvolvement': 'job_involvement',
    'JobLevel': 'job_level',
    'JobRole': 'job_role',
    'JobSatisfaction': 'job_satisfaction',
    'MaritalStatus': 'marital_status',
    'MonthlyIncome': 'monthly_income',
    'MonthlyRate': 'monthly_rate',
    'NumCompaniesWorked': 'num_companies_worked',
    'Over18': 'over_18',
    'OverTime': 'overtime',
    'PercentSalaryHike': 'percent_salary_hike',
    'PerformanceRating': 'performance_rating',
    'RelationshipSatisfaction': 'relationship_satisfaction',
    'StandardHours': 'standard_hours',
    'StockOptionLevel': 'stock_option_level',
    'TotalWorkingYears': 'total_working_years',
    'TrainingTimesLastYear': 'training_times_last_year',
    'WorkLifeBalance': 'work_life_balance',
    'YearsAtCompany': 'years_at_company',
    'YearsInCurrentRole': 'years_in_current_role',
    'YearsSinceLastPromotion': 'years_since_last_promotion',
    'YearsWithCurrManager': 'years_with_curr_manager'
}
df = df.rename(columns=cols_map)

df['attrition'] = df['attrition'].str.strip().str.title()
df['overtime'] = df['overtime'].str.strip().str.title()
df['gender'] = df['gender'].str.strip().str.title()
df['business_travel'] = df['business_travel'].str.strip()
df['marital_status'] = df['marital_status'].str.strip().str.title()
df['department'] = df['department'].str.strip()
df['job_role'] = df['job_role'].str.strip()
df['education_field'] = df['education_field'].str.strip()

df['attrition_flag'] = df['attrition'].map({'Yes': 1, 'No': 0})
df['overtime_flag'] = df['overtime'].map({'Yes': 1, 'No': 0})

df.to_csv('data/processed/hr_employee_attrition_cleaned.csv', index=False)
print(f"Cleaned shape: {df.shape}")
print(f"Missing values:\n{df.isnull().sum()}")
