name = input("Enter the name of the patient: ").strip()
age = int(input("Enter the age of the patient: "))

if age>60:
    print("patient is elligible as a adult and discount will be granted")
else:
    print("patient is not elligible")
print("provide the details")
account = input('Enter the account number: ')




print("--------patient details---------")
print(f"patient name: {name.capitalize()}")
print("category : adult")
print(f"Age of the patient: {age}")
print(f"Account number: {account}")

