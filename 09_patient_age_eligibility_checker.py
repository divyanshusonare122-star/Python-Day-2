age = int(input("Enter the patient's age: "))

if age < 18:
    print("Patient Category: Minor")
    print("The patient is below 18 years of age.")

elif age >= 18 and age < 60:
    print("Patient Category: Adult")
    print("The patient is between 18 and 59 years of age.")

else:
    print("Patient Category: Senior Citizen")
    print("The patient is 60 years of age or above.")

