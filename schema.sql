CREATE DATABASE IF NOT EXISTS payroll_db;
USE payroll_db;

CREATE TABLE employee_payroll (
    empno INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    job VARCHAR(20),
    BasicSalary FLOAT,
    DA FLOAT,
    HRA FLOAT,
    GrossSalary FLOAT,
    Tax FLOAT,
    NetSalary FLOAT
);
