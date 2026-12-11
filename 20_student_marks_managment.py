# Student Marks Management System

# Create a program that:
# 1. Takes the names of five students.
# 2. Stores their marks in a list.
# 3. Calculates the total marks.
# 4. Calculates the average marks.
# 5. Displays the highest marks.
# 6. Displays the lowest marks.
# 7. Displays all students' marks.






number = int(input("Enter the number of student: "))
marks =[]
for i in range(number):
    markss = int(input("enter the  marks of the student: "))
    marks.append(markss)

total_marks = sum(marks)
average_marks = total_marks/number
highesr_marks = max(marks)
lowest_marks = min(marks)


print(f'total marks {total_marks}')
print(f'Average marks : {average_marks}')
print(f"the highet marks :{highesr_marks}")
print(f"the lowest marks :{lowest_marks}")
print(marks) 

