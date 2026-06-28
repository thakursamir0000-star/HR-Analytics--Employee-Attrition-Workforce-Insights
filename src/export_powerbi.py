import pandas as pd
import numpy as np
import os

os.makedirs('exports', exist_ok=True)

df = pd.read_csv('data/processed/hr_employee_attrition_enhanced.csv')

exec_kpi = pd.DataFrame({
    'Metric': ['Total Employees', 'Attrition Rate', 'Avg Age', 'Avg Monthly Income',
               'Avg Years at Company', 'Avg Satisfaction', 'Avg Work-Life Balance'],
    'Value': [
        len(df),
        round(df['attrition_flag'].mean() * 100, 2),
        round(df['age'].mean(), 1),
        round(df['monthly_income'].mean(), 0),
        round(df['years_at_company'].mean(), 1),
        round(df['job_satisfaction'].mean(), 2),
        round(df['work_life_balance'].mean(), 2)
    ]
})
exec_kpi.to_csv('exports/executive_kpi.csv', index=False)

dept_summary = df.groupby('department').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean'),
    avg_age=('age', 'mean')
).reset_index()
dept_summary['attrition_rate'] = round(dept_summary['attrition_rate'] * 100, 2)
dept_summary.to_csv('exports/department_summary.csv', index=False)

salary_summary = df.groupby('salary_band').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean')
).reset_index()
salary_summary['attrition_rate'] = round(salary_summary['attrition_rate'] * 100, 2)
salary_summary.to_csv('exports/salary_summary.csv', index=False)

attrition_summary = df.groupby('attrition').agg(
    count=('employee_number', 'count'),
    avg_age=('age', 'mean'),
    avg_income=('monthly_income', 'mean'),
    avg_years_at_co=('years_at_company', 'mean'),
    avg_satisfaction=('job_satisfaction', 'mean')
).reset_index()
attrition_summary.to_csv('exports/attrition_summary.csv', index=False)

gender_summary = df.groupby('gender').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean')
).reset_index()
gender_summary['attrition_rate'] = round(gender_summary['attrition_rate'] * 100, 2)
gender_summary.to_csv('exports/gender_summary.csv', index=False)

age_summary = df.groupby('age_group').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean')
).reset_index()
age_summary['attrition_rate'] = round(age_summary['attrition_rate'] * 100, 2)
age_summary.to_csv('exports/age_summary.csv', index=False)

job_role_summary = df.groupby('job_role').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean'),
    avg_satisfaction=('job_satisfaction', 'mean')
).reset_index()
job_role_summary['attrition_rate'] = round(job_role_summary['attrition_rate'] * 100, 2)
job_role_summary.to_csv('exports/job_role_summary.csv', index=False)

education_summary = df.groupby('education').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean')
).reset_index()
education_summary['attrition_rate'] = round(education_summary['attrition_rate'] * 100, 2)
education_summary.to_csv('exports/education_summary.csv', index=False)

overtime_summary = df.groupby('overtime').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean'),
    avg_income=('monthly_income', 'mean')
).reset_index()
overtime_summary['attrition_rate'] = round(overtime_summary['attrition_rate'] * 100, 2)
overtime_summary.to_csv('exports/overtime_summary.csv', index=False)

satisfaction_summary = df.groupby('job_satisfaction').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean')
).reset_index()
satisfaction_summary['attrition_rate'] = round(satisfaction_summary['attrition_rate'] * 100, 2)
satisfaction_summary.to_csv('exports/satisfaction_summary.csv', index=False)

worklife_summary = df.groupby('work_life_balance').agg(
    employee_count=('employee_number', 'count'),
    attrition_count=('attrition_flag', 'sum'),
    attrition_rate=('attrition_flag', 'mean')
).reset_index()
worklife_summary['attrition_rate'] = round(worklife_summary['attrition_rate'] * 100, 2)
worklife_summary.to_csv('exports/worklife_summary.csv', index=False)

print("Power BI export CSVs generated: 10 files in exports/")
