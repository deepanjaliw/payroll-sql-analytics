-- 1. Total payroll cost
SELECT SUM(NetSalary) AS total_payroll_cost
FROM employee_payroll;

-- 2. Average salary
SELECT AVG(NetSalary) AS average_salary
FROM employee_payroll;

-- 3. Highest and lowest paid employees
SELECT name, NetSalary
FROM employee_payroll
WHERE NetSalary = (SELECT MAX(NetSalary) FROM employee_payroll)
   OR NetSalary = (SELECT MIN(NetSalary) FROM employee_payroll);

-- 4. Salary distribution by job role
SELECT job, COUNT(*) AS total_employees,
SUM(NetSalary) AS total_salary,
AVG(NetSalary) AS avg_salary
FROM employee_payroll
GROUP BY job
ORDER BY total_salary DESC;

-- 5. Employees earning above company average
SELECT empno, name, job, NetSalary
FROM employee_payroll
WHERE NetSalary > (
    SELECT AVG(NetSalary) FROM employee_payroll
);

-- 6. Tax contribution by job role
SELECT job, SUM(Tax) AS total_tax
FROM employee_payroll
GROUP BY job
ORDER BY total_tax DESC;

-- 7. Top 3 highest paid employees
SELECT name, job, NetSalary
FROM employee_payroll
ORDER BY NetSalary DESC
LIMIT 3;

-- 8. Payroll cost percentage by job role
SELECT job,
ROUND(SUM(NetSalary) * 100 / (SELECT SUM(NetSalary) FROM employee_payroll),2)
AS payroll_percentage
FROM employee_payroll
GROUP BY job;

-- 9. Detect salary outliers (above 1.5x average)
SELECT name, job, NetSalary
FROM employee_payroll
WHERE NetSalary > (
    SELECT AVG(NetSalary)*1.5 FROM employee_payroll
);

-- 10. Count employees per role
SELECT job, COUNT(*) AS total
FROM employee_payroll
GROUP BY job;
