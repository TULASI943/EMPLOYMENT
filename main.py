# Employee Payroll and Deduction Analysis

print("===== EMPLOYEE PAYROLL SYSTEM =====")

name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")

basic = float(input("Enter basic salary: "))
overtime_hours = float(input("Enter overtime hours: "))
incentive = float(input("Enter incentives: "))

# Calculate allowances
hra = basic * 0.20
da = basic * 0.10

# Calculate overtime payment
overtime_pay = overtime_hours * 200

# Calculate gross salary
gross = basic + hra + da + overtime_pay + incentive

# Calculate progressive deductions
if gross <= 20000:
    deduction = 0

elif gross <= 40000:
    deduction = (gross - 20000) * 0.05

else:
    deduction = (20000 * 0.05) + ((gross - 40000) * 0.10)

# Calculate net salary
net_salary = gross - deduction

# Display salary statement
print("\n========== SALARY STATEMENT ==========")

print("Employee Name       :", name)
print("Employee ID         :", emp_id)
print("--------------------------------------")
print("Basic Salary        : Rs.", basic)
print("HRA                 : Rs.", hra)
print("DA                  : Rs.", da)
print("Overtime Payment    : Rs.", overtime_pay)
print("Incentives          : Rs.", incentive)
print("--------------------------------------")
print("Gross Salary        : Rs.", gross)
print("Total Deduction     : Rs.", deduction)
print("Net Salary          : Rs.", net_salary)
print("======================================")
