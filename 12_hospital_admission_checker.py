# program for hirng in the hospital and it generate the patient id for the patient


name = input("Enter your name: ").strip()
age = int(input("Enter you age: "))
age1=str(age)
patient_id = name[:3] + age1

if age<18:
    print(" --sorry you are not elligible --")
elif age>18 and age<50:
    print("you are elligible")
experince = int(input("how many years of the experience fo you have: "))
if experince==1:
    print('you are elligible')
    print(f'your patient id id {patient_id.upper()}')
    print(f'you this id for the login!!')
    print(f"welcome !! {name.capitalize()}")

