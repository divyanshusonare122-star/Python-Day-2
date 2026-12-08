#Task 8: Generate a Patient ID using the first three letters of the patient's name and their age.

name = input("enter the name of the patient : ").strip()
store = name[0:3]
age = input('Enter the age of the patient : ')
print(store.upper()+age)













