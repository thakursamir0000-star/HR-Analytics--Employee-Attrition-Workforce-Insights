-- View 1: Department-level attrition summary
CREATE OR REPLACE VIEW v_department_attrition AS
SELECT department, COUNT(*) AS total_employees,
       SUM(attrition_flag) AS attrition_count,
       ROUND(SUM(attrition_flag) * 100.0 / COUNT(*), 2) AS attrition_rate,
       ROUND(AVG(monthly_income), 0) AS avg_income,
       ROUND(AVG(age), 1) AS avg_age,
       ROUND(AVG(job_satisfaction), 2) AS avg_satisfaction,
       ROUND(AVG(work_life_balance), 2) AS avg_work_life
FROM employees GROUP BY department;

-- View 2: Job role performance summary
CREATE OR REPLACE VIEW v_job_role_performance AS
SELECT job_role, COUNT(*) AS total_employees,
       ROUND(AVG(performance_rating), 2) AS avg_performance,
       ROUND(AVG(job_satisfaction), 2) AS avg_satisfaction,
       ROUND(AVG(monthly_income), 0) AS avg_income,
       ROUND(AVG(years_at_company), 1) AS avg_tenure
FROM employees GROUP BY job_role;

-- View 3: High attrition risk profile
CREATE OR REPLACE VIEW v_high_attrition_risk AS
SELECT employee_number, age, gender, department, job_role, marital_status,
       overtime, job_satisfaction, environment_satisfaction, work_life_balance,
       years_at_company, monthly_income
FROM employees
WHERE job_satisfaction <= 2 AND overtime = 'Yes';

-- View 4: Salary band distribution
CREATE OR REPLACE VIEW v_salary_band_distribution AS
SELECT salary_band, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS attrition_count,
       ROUND(AVG(monthly_income), 0) AS avg_income,
       ROUND(AVG(age), 1) AS avg_age
FROM employees GROUP BY salary_band ORDER BY salary_band;

-- View 5: Employee demographics overview
CREATE OR REPLACE VIEW v_employee_demographics AS
SELECT age_group, gender, marital_status, COUNT(*) AS count,
       ROUND(AVG(monthly_income), 0) AS avg_income,
       ROUND(AVG(job_satisfaction), 2) AS avg_satisfaction
FROM employees GROUP BY age_group, gender, marital_status;
