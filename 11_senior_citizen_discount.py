name = input("Enter the name of the patient : ").stip()
age = int(input("Enter the age of the patient: "))
if age >=60:
    print(f"{name.capitalize()} is a adult guy")
    print("you have 30% discount")
else :
    print("as you are no adult no discount applied ")