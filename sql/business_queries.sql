-- ============================================================
-- 50+ Business SQL Queries – HR Analytics
-- ============================================================

-- -------------------------------------------------------
-- BASIC SQL
-- -------------------------------------------------------

-- 1. List all employees
SELECT * FROM employees;

-- 2. Show specific columns
SELECT employee_number, age, gender, department, job_role FROM employees;

-- 3. Count total employees
SELECT COUNT(*) AS total_employees FROM employees;

-- 4. Show distinct departments
SELECT DISTINCT department FROM employees;

-- 5. Show distinct job roles
SELECT DISTINCT job_role FROM employees;

-- 6. Show distinct education fields
SELECT DISTINCT education_field FROM employees;

-- -------------------------------------------------------
-- FILTERING (WHERE)
-- -------------------------------------------------------

-- 7. Employees who left the company
SELECT * FROM employees WHERE attrition = 'Yes';

-- 8. Employees with high income (>10000)
SELECT * FROM employees WHERE monthly_income > 10000;

-- 9. Young employees (< 30)
SELECT * FROM employees WHERE age < 30;

-- 10. Employees with overtime
SELECT * FROM employees WHERE overtime = 'Yes';

-- 11. Employees with low satisfaction (< 3)
SELECT * FROM employees WHERE job_satisfaction < 3;

-- 12. Employees with poor work-life balance (< 3)
SELECT * FROM employees WHERE work_life_balance < 3;

-- 13. Single employees who left
SELECT * FROM employees WHERE marital_status = 'Single' AND attrition = 'Yes';

-- 14. Frequent travelers who left
SELECT * FROM employees WHERE business_travel = 'Travel_Frequently' AND attrition = 'Yes';

-- 15. Employees with >10 years at company
SELECT * FROM employees WHERE years_at_company > 10;

-- 16. R&D department employees
SELECT * FROM employees WHERE department = 'Research & Development';

-- -------------------------------------------------------
-- GROUP BY & AGGREGATIONS
-- -------------------------------------------------------

-- 17. Attrition count by department
SELECT department, COUNT(*) AS total, SUM(attrition_flag) AS attrition_count
FROM employees GROUP BY department ORDER BY attrition_count DESC;

-- 18. Average salary by department
SELECT department, ROUND(AVG(monthly_income), 0) AS avg_salary
FROM employees GROUP BY department ORDER BY avg_salary DESC;

-- 19. Employee count by job role
SELECT job_role, COUNT(*) AS employee_count
FROM employees GROUP BY job_role ORDER BY employee_count DESC;

-- 20. Attrition rate by job role
SELECT job_role, COUNT(*) AS total,
       SUM(attrition_flag) AS attrition_count,
       ROUND(SUM(attrition_flag) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees GROUP BY job_role ORDER BY attrition_rate DESC;

-- 21. Average age by department
SELECT department, ROUND(AVG(age), 1) AS avg_age
FROM employees GROUP BY department;

-- 22. Average years at company by attrition status
SELECT attrition, ROUND(AVG(years_at_company), 1) AS avg_years
FROM employees GROUP BY attrition;

-- 23. Attrition by gender
SELECT gender, COUNT(*) AS total,
       SUM(attrition_flag) AS attrition_count,
       ROUND(SUM(attrition_flag) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees GROUP BY gender;

-- 24. Attrition by education level
SELECT education, COUNT(*) AS total,
       SUM(attrition_flag) AS attrition_count,
       ROUND(SUM(attrition_flag) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM employees GROUP BY education ORDER BY education;

-- 25. Employee count by salary band
SELECT salary_band, COUNT(*) AS employee_count
FROM employees GROUP BY salary_band ORDER BY salary_band;

-- -------------------------------------------------------
-- HAVING
-- -------------------------------------------------------

-- 26. Departments with >5 attrition cases
SELECT department, SUM(attrition_flag) AS attrition_count
FROM employees GROUP BY department HAVING SUM(attrition_flag) > 5;

-- 27. Job roles with avg salary > 5000
SELECT job_role, ROUND(AVG(monthly_income), 0) AS avg_salary
FROM employees GROUP BY job_role HAVING AVG(monthly_income) > 5000;

-- 28. Age groups with attrition rate > 15%
SELECT age_group, COUNT(*) AS total, SUM(attrition_flag) AS att,
       ROUND(SUM(attrition_flag) * 100.0 / COUNT(*), 2) AS att_rate
FROM employees GROUP BY age_group HAVING SUM(attrition_flag) * 100.0 / COUNT(*) > 15;

-- -------------------------------------------------------
-- CASE STATEMENTS
-- -------------------------------------------------------

-- 29. Salary category labels
SELECT employee_number, monthly_income,
       CASE WHEN monthly_income < 3000 THEN 'Very Low'
            WHEN monthly_income < 5000 THEN 'Low'
            WHEN monthly_income < 7500 THEN 'Medium'
            WHEN monthly_income < 10000 THEN 'High'
            ELSE 'Very High' END AS salary_category
FROM employees;

-- 30. Performance tier labels
SELECT employee_number, performance_rating,
       CASE WHEN performance_rating <= 2 THEN 'Low Performer'
            WHEN performance_rating = 3 THEN 'Average Performer'
            ELSE 'High Performer' END AS performance_tier
FROM employees;

-- 31. Tenure category
SELECT employee_number, years_at_company,
       CASE WHEN years_at_company < 2 THEN 'New Hire'
            WHEN years_at_company < 5 THEN 'Short Tenure'
            WHEN years_at_company < 10 THEN 'Mid Tenure'
            ELSE 'Long Tenure' END AS tenure_category
FROM employees;

-- -------------------------------------------------------
-- SUBQUERIES
-- -------------------------------------------------------

-- 32. Employees earning above department average
SELECT e1.employee_number, e1.department, e1.monthly_income,
       (SELECT ROUND(AVG(monthly_income), 0) FROM employees e2 WHERE e2.department = e1.department) AS dept_avg
FROM employees e1
WHERE e1.monthly_income > (SELECT AVG(monthly_income) FROM employees e2 WHERE e2.department = e1.department);

-- 33. Departments with above-average attrition
SELECT department, ROUND(AVG(attrition_flag) * 100, 2) AS att_rate
FROM employees GROUP BY department
HAVING AVG(attrition_flag) > (SELECT AVG(attrition_flag) FROM employees);

-- 34. Highest paid employee per department
SELECT department, employee_number, monthly_income
FROM employees e1
WHERE monthly_income = (SELECT MAX(monthly_income) FROM employees e2 WHERE e2.department = e1.department);

-- 35. Employees with more years than department average
SELECT employee_number, department, years_at_company,
       (SELECT ROUND(AVG(years_at_company), 1) FROM employees e2 WHERE e2.department = e1.department) AS dept_avg_years
FROM employees e1
WHERE years_at_company > (SELECT AVG(years_at_company) FROM employees e2 WHERE e2.department = e1.department);

-- -------------------------------------------------------
-- CTEs (Common Table Expressions)
-- -------------------------------------------------------

-- 36. Department attrition summary using CTE
WITH dept_stats AS (
    SELECT department, COUNT(*) AS total, SUM(attrition_flag) AS att_count
    FROM employees GROUP BY department
)
SELECT department, total, att_count, ROUND(att_count * 100.0 / total, 2) AS attrition_rate
FROM dept_stats ORDER BY attrition_rate DESC;

-- 37. High-risk employees (young + low satisfaction + overtime)
WITH high_risk AS (
    SELECT * FROM employees
    WHERE age < 35 AND job_satisfaction <= 2 AND overtime = 'Yes'
)
SELECT COUNT(*) AS high_risk_count, ROUND(AVG(attrition_flag) * 100, 2) AS actual_attrition_rate
FROM high_risk;

-- 38. Salary ranking within department using CTE
WITH ranked_salaries AS (
    SELECT department, employee_number, monthly_income,
           RANK() OVER (PARTITION BY department ORDER BY monthly_income DESC) AS rank
    FROM employees
)
SELECT * FROM ranked_salaries WHERE rank <= 3;

-- -------------------------------------------------------
-- VIEWS
-- -------------------------------------------------------

-- 39. View: Department attrition summary
CREATE OR REPLACE VIEW v_department_attrition AS
SELECT department, COUNT(*) AS total_employees,
       SUM(attrition_flag) AS attrition_count,
       ROUND(AVG(monthly_income), 0) AS avg_income,
       ROUND(AVG(age), 1) AS avg_age
FROM employees GROUP BY department;

-- 40. View: Employee performance summary
CREATE OR REPLACE VIEW v_employee_performance AS
SELECT employee_number, age, department, job_role, monthly_income,
       performance_rating, job_satisfaction, work_life_balance, attrition
FROM employees;

-- 41. View: High attrition risk employees
CREATE OR REPLACE VIEW v_high_attrition_risk AS
SELECT * FROM employees
WHERE job_satisfaction <= 2 AND overtime = 'Yes' AND years_at_company < 3;

-- -------------------------------------------------------
-- WINDOW FUNCTIONS
-- -------------------------------------------------------

-- 42. Running total of employees by department
SELECT department, employee_number,
       COUNT(*) OVER (PARTITION BY department ORDER BY employee_number) AS running_total
FROM employees;

-- 43. Average salary vs department average
SELECT employee_number, department, monthly_income,
       AVG(monthly_income) OVER (PARTITION BY department) AS dept_avg_salary,
       monthly_income - AVG(monthly_income) OVER (PARTITION BY department) AS salary_diff
FROM employees;

-- 44. Employee count per job role with overall total
SELECT job_role, COUNT(*) AS role_count,
       SUM(COUNT(*)) OVER () AS total_employees,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM employees GROUP BY job_role ORDER BY role_count DESC;

-- 45. Rolling attrition count by age
SELECT age, COUNT(*) AS emp_count,
       SUM(COUNT(*)) OVER (ORDER BY age) AS rolling_total
FROM employees WHERE attrition = 'Yes' GROUP BY age ORDER BY age;

-- -------------------------------------------------------
-- RANKING FUNCTIONS
-- -------------------------------------------------------

-- 46. Top 5 highest paid employees
SELECT employee_number, department, job_role, monthly_income,
       RANK() OVER (ORDER BY monthly_income DESC) AS income_rank
FROM employees ORDER BY income_rank LIMIT 5;

-- 47. Top 3 earners per department
SELECT department, employee_number, monthly_income,
       RANK() OVER (PARTITION BY department ORDER BY monthly_income DESC) AS dept_rank
FROM employees ORDER BY department, dept_rank;

-- 48. Longest tenure per department
SELECT department, employee_number, years_at_company,
       RANK() OVER (PARTITION BY department ORDER BY years_at_company DESC) AS tenure_rank
FROM employees ORDER BY department, tenure_rank;

-- 49. Densely ranked by job satisfaction
SELECT employee_number, job_satisfaction,
       DENSE_RANK() OVER (ORDER BY job_satisfaction DESC) AS satisfaction_rank
FROM employees ORDER BY satisfaction_rank;

-- 50. Employee income percentile using NTILE
SELECT employee_number, department, monthly_income,
       NTILE(4) OVER (ORDER BY monthly_income) AS income_quartile,
       CASE NTILE(4) OVER (ORDER BY monthly_income)
           WHEN 1 THEN 'Bottom 25%'
           WHEN 2 THEN '25-50%'
           WHEN 3 THEN '50-75%'
           WHEN 4 THEN 'Top 25%'
       END AS income_percentile
FROM employees ORDER BY monthly_income DESC;

-- 51. Row number by hire order (employee_number as proxy)
SELECT employee_number, department, job_role,
       ROW_NUMBER() OVER (PARTITION BY department ORDER BY employee_number) AS dept_employee_number
FROM employees;

-- 52. Lag – previous employee's salary
SELECT employee_number, department, monthly_income,
       LAG(monthly_income, 1) OVER (ORDER BY employee_number) AS prev_income,
       monthly_income - LAG(monthly_income, 1) OVER (ORDER BY employee_number) AS income_diff
FROM employees;

-- 53. Lead – next employee's salary
SELECT employee_number, department, monthly_income,
       LEAD(monthly_income, 1) OVER (ORDER BY employee_number) AS next_income
FROM employees;
