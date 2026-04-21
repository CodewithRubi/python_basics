# Q18. Salary Calculation Program
# Write a program that: - takes yearly salary as input - calculates monthly salary - calculates salary after
# adding 10% bonus - prints both results

# Taking yearly salary
salary = float(input("Enter your yearly salary: "))

# Monthly salary
monthly_salary = salary / 12

# Salary after 10% bonus
bonus_salary = salary + (salary * 0.10)

# Printing results
print("Monthly Salary:", monthly_salary)
print("Salary after 10% bonus:", bonus_salary)