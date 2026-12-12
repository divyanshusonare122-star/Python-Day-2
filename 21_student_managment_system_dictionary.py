#  Project 1: Student Management System
#  Requirements:
#  1. Create an empty dictionary.
#  2. Ask the user to enter a student's name.
#  3. Ask for the student's roll number.
#  4. Ask for marks in three subjects.
#  5. Store all information in a dictionary.
#  6. Calculate total marks.
#  7. Calculate percentage.
#  8. Display the complete student record.



student = {}
subjectss_name = []
total_marks = 0
number = int(input("Enter the number of student: "))
no_sub = int(input("Enter the number of subject: "))
for i in range(1,number+1):
    std_name = str(input("Enter the name:"))
    student[f"student {i} name:"] = std_name
    roll_number = int(input("Enterr the roll number of the student: "))
    student[f"student {i} rollnumber"]=roll_number
    for j in range(1,no_sub+1):
        subjects = input("enter the name of the subject:")
        subjectss_name.append(subjects)
        student[f"subject{i}{j}"] = subjects
        marks = int(input(f"Enter {subjects} marks :"))
        student[f" {subjects} marks :"] = marks
        total_marks +=marks


averrage = total_marks/no_sub

print(student)
print(f"the average marks :{averrage}")
print(student)

for i in subjectss_name:
    print(subjectss_name)








