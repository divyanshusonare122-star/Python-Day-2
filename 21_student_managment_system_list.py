#  Project 1: Student Management System
#  Requirements:
#  1. Create an empty list.
#  2. Ask the user to enter a student's name.
#  3. Ask for the student's roll number.
#  4. Ask for marks in three subjects.
#  5. Store all information in a dictionary.
#  6. Calculate total marks.
#  7. Calculate percentage.
#  8. Display the complete student record.

# program with the help of list
student = []
std_rollnumber = []
std_sub = []
marks=[]
no_of_student = int(input("Enter the number of the student: "))
number_of_subject = int(input("Enter the number of subject: "))
for k in range(number_of_subject):
    name= str(input("Enter the name of the subject"))
    std_sub.append(name)


for i  in range(no_of_student):
    student_name = str(input("Enter  your name: "))
    student.append(student_name)
    std_roll = int(input("Enter the rollnumber of the student: "))
    std_rollnumber.append(std_roll)
    for j in std_sub:
        marks_ = int(input(f"Enter the  marks in {j}:" ))
        marks.append(marks_)

for m in range(1):
    print(f"name of the student :{student[m]}")
    print(f"Rollumber of the student:{std_rollnumber[m]}")
    print(f"marks of the student in {std_sub[m]} is {marks[m]}")
    print(f"marks of the student in {std_sub[m+1]} is {marks[m+1]}")
    print(f"marks of the student in {std_sub[m+2]} is {marks[m+2]}")


