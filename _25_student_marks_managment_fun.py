print("=============================")
print("   STUDENT MANAGMENT SYSTEM  ")
print("=============================")
name = input("Enter the name of the student: ")
roll = input("Enter the roll number: ")
clas = input("Enter the class: ")
number = int(input("Enter the number of subject"))
subjects = []
dictionary = {}
print("Enter marks")
for i in range(1,number+1):
    subject = input(f"Enter the {i} subect: ")
    subjects.append(subject)
total = 0
for sub in subjects:
    marks = int(input(f"Enter the mark in {sub} : "))
    dictionary[sub] = marks
    total+=marks

percentage = total/(100*number)*100


def performance(percentage,total_marks):
    if percentage<50:
        grade = "C"
    elif percentage<80:
        grade = "B"
    else :
        grade = "A"
    print(f"student Percentage: {percentage}")
    print(f"TOtal marks       : {total_marks}")
    print(f"grade             :{grade}")

    
      


print("==============================")
print("=====STUDENT REPORT==========")
print("==============================")

print(f"Student name: {name}")
print(f"rollno      : {roll}")
print(f"class       : {clas}")

print("                                ")
print("--------------------------------")
print("                                ")


print("subject       marks")
for key,value in dictionary.items():
    print(key,"     ",value)
print("                                ")
print("--------------------------------")

result = performance(percentage,total)

print("--------------------------------")
