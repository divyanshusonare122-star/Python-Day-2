1. # Accept the patient's full name.
2. # Accept their age.
3. # Accept their city.
4. # Format the name using title().
5. # Display all information using an f-string.

patient_name = input('Enter the patient full name : ')
patient_age = input('Enter the patient age : ')
patient_city = input('Enter the patient city : ')


print('---------patient Detail-------')
print(f"name of the patient : {patient_name.title()}")
print(f"patient age : {patient_age} ")
print(f"patient city : {patient_city}")