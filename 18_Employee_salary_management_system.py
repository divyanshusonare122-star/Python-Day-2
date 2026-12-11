#  1. Employee Salary Management System
#  Objective: Create a program to manage employee salaries.

#  Your program should:
#  1. Ask the user how many employees are in the company.
#  2. Take the names of all employees.
#  3. Store their monthly salaries in a list.
#  4. Calculate the total salary expenditure.
#  5. Calculate the average salary.
#  6. Display the highest salary.
#  7. Display the lowest salary.
#  8. Display all employee salaries in descending order.
#  9. Count employees earning more than ₹30,000.
#  Concepts: Lists, append(), sum(), max(), min(), sort(), loops, conditions.

employees = int(input("Enter the number of employees in the company: "))
name =[]
salary =[]
for i in range(employees):
    names_of_the_employee = input("Enter the name of the employee: ")
    name.append(names_of_the_employee)
    salary_of_the_employee = int(input("Enter the salary of the employee: "))
    salary.append(salary_of_the_employee)
j=0
print(name)
print(salary)
total_slary = sum(salary)
avg_salary = total_slary/employees
highest_salary = max(salary)
lowest_salary = min(salary)
salary.sort(reverse=True)
print(f"the highest salary {highest_salary}")
print(f"the lowest salary {lowest_salary}")
print(f"The employee salary in descending order : {salary}")
for high in salary:
    if high>=30000:
        j+=1
print(f"{j} employees earning more than 30k")