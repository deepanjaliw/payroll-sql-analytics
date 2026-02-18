import mysql.connector as ms
from tabulate import tabulate

print("=== Payroll Analytics System ===")

db = input("Enter database name: ")

# connect mysql
mydb = ms.connect(
    host="localhost",
    user="root",
    password="134340"
)

cursor = mydb.cursor()

# create db
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db}")
cursor.execute(f"USE {db}")

print("Database ready.")

# create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS employee_payroll (
    empno INT PRIMARY KEY,
    name VARCHAR(50),
    job VARCHAR(30),
    BasicSalary FLOAT,
    DA FLOAT,
    HRA FLOAT,
    GrossSalary FLOAT,
    Tax FLOAT,
    NetSalary FLOAT
)
""")

print("Table ready.")

# ---------------- MENU ----------------
while True:
    print("\n==============================")
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Run SQL Analytics Dashboard")
    print("4. Exit")
    print("==============================")

    choice = input("Enter choice: ")

    # ADD EMPLOYEE
    if choice == "1":
        try:
            empno = int(input("Employee ID: "))
            name = input("Name: ")
            job = input("Job: ")
            basic = float(input("Basic salary: "))

            if job.lower() == "manager":
                da = basic * 0.45
                hra = basic * 0.30
                tax = basic * 0.15
            elif job.lower() == "officer":
                da = basic * 0.50
                hra = basic * 0.35
                tax = basic * 0.20
            else:
                da = basic * 0.40
                hra = basic * 0.25
                tax = basic * 0.10

            gross = basic + da + hra
            net = gross - tax

            cursor.execute("""
            INSERT INTO employee_payroll
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (empno,name,job,basic,da,hra,gross,tax,net))

            mydb.commit()
            print("Employee added successfully.")

        except Exception as e:
            print("Error:", e)

    # VIEW ALL
    elif choice == "2":
        cursor.execute("SELECT * FROM employee_payroll")
        data = cursor.fetchall()

        headers = ["ID","Name","Job","Basic","DA","HRA","Gross","Tax","Net"]
        print(tabulate(data, headers=headers, tablefmt="grid"))

    # ANALYTICS DASHBOARD
    elif choice == "3":
        print("\n=== BUSINESS ANALYTICS DASHBOARD ===\n")

        queries = [
            ("Total Payroll Cost",
             "SELECT SUM(NetSalary) FROM employee_payroll"),

            ("Average Salary",
             "SELECT AVG(NetSalary) FROM employee_payroll"),

            ("Highest Paid Employee",
             "SELECT name, NetSalary FROM employee_payroll ORDER BY NetSalary DESC LIMIT 1"),

            ("Total Tax Collected",
             "SELECT SUM(Tax) FROM employee_payroll"),

            ("Top 3 Highest Salaries",
             "SELECT name, job, NetSalary FROM employee_payroll ORDER BY NetSalary DESC LIMIT 3"),

            ("Employees above average salary",
             """SELECT name, NetSalary FROM employee_payroll 
                WHERE NetSalary > (SELECT AVG(NetSalary) FROM employee_payroll)"""),

            ("Payroll distribution by job",
             """SELECT job, SUM(NetSalary) FROM employee_payroll GROUP BY job""")
        ]

        for title, q in queries:
            print("\n---", title, "---")
            cursor.execute(q)
            result = cursor.fetchall()
            print(tabulate(result))

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")
