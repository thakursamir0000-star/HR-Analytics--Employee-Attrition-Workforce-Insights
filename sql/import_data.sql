\copy employees FROM 'data/processed/hr_employee_attrition_enhanced.csv' DELIMITER ',' CSV HEADER;

SELECT COUNT(*) AS total_records FROM employees;
SELECT * FROM employees LIMIT 10;
