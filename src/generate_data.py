import pandas as pd
import numpy as np
import os

np.random.seed(42)

n = 1470

education_fields = {1: 'Life Sciences', 2: 'Medical', 3: 'Marketing', 4: 'Technical', 5: 'Human Resources'}
departments = ['Research & Development', 'Sales', 'Human Resources']
job_roles = [
    'Sales Executive', 'Research Scientist', 'Laboratory Technician',
    'Manufacturing Director', 'Healthcare Representative', 'Manager',
    'Sales Representative', 'Research Director', 'Human Resources'
]
business_travel = ['Travel_Frequently', 'Travel_Rarely', 'Non-Travel']
gender = ['Male', 'Female']
over18 = ['Y', 'N']
marital_status = ['Single', 'Married', 'Divorced']
overtime = ['Yes', 'No']
attrition = ['No', 'Yes']

data = {
    'Age': np.random.randint(18, 60, n),
    'Attrition': np.random.choice(attrition, n, p=[0.84, 0.16]),
    'BusinessTravel': np.random.choice(business_travel, n, p=[0.2, 0.6, 0.2]),
    'DailyRate': np.random.randint(100, 1500, n),
    'Department': np.random.choice(departments, n, p=[0.6, 0.3, 0.1]),
    'DistanceFromHome': np.random.randint(1, 30, n),
    'Education': np.random.randint(1, 6, n),
    'EducationField': [education_fields[np.random.randint(1, 6)] for _ in range(n)],
    'EmployeeCount': 1,
    'EmployeeNumber': np.arange(1, n + 1),
    'EnvironmentSatisfaction': np.random.randint(1, 5, n),
    'Gender': np.random.choice(gender, n),
    'HourlyRate': np.random.randint(30, 100, n),
    'JobInvolvement': np.random.randint(1, 5, n),
    'JobLevel': np.random.randint(1, 6, n),
    'JobRole': np.random.choice(job_roles, n),
    'JobSatisfaction': np.random.randint(1, 5, n),
    'MaritalStatus': np.random.choice(marital_status, n),
    'MonthlyIncome': np.random.randint(2000, 20000, n),
    'MonthlyRate': np.random.randint(2000, 25000, n),
    'NumCompaniesWorked': np.random.randint(0, 10, n),
    'Over18': 'Y',
    'OverTime': np.random.choice(overtime, n, p=[0.3, 0.7]),
    'PercentSalaryHike': np.random.randint(5, 26, n),
    'PerformanceRating': np.random.choice([1, 2, 3, 4], n, p=[0.05, 0.1, 0.6, 0.25]),
    'RelationshipSatisfaction': np.random.randint(1, 5, n),
    'StandardHours': 80,
    'StockOptionLevel': np.random.randint(0, 4, n),
    'TotalWorkingYears': np.random.randint(0, 40, n),
    'TrainingTimesLastYear': np.random.randint(0, 7, n),
    'WorkLifeBalance': np.random.randint(1, 5, n),
    'YearsAtCompany': np.random.randint(0, 40, n),
    'YearsInCurrentRole': np.random.randint(0, 20, n),
    'YearsSinceLastPromotion': np.random.randint(0, 15, n),
    'YearsWithCurrManager': np.random.randint(0, 20, n),
}

df = pd.DataFrame(data)

df['TotalWorkingYears'] = np.where(df['TotalWorkingYears'] < df['YearsAtCompany'],
                                   df['YearsAtCompany'] + np.random.randint(0, 5, n), df['TotalWorkingYears'])

os.makedirs('data/raw', exist_ok=True)
df.to_csv('data/raw/hr_employee_attrition_raw.csv', index=False)
print(f"Dataset created: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Columns: {list(df.columns)}")
