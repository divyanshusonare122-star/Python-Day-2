number = int(input("Enter the number of patients: "))

count = 1
total_expenses = 0

while count <= number:

    print(f"\nEnter details of patient {count}")

    name = input("Enter patient name: ")
    consultation_fee = float(input("Enter consultation fee: "))
    medicine_charges = float(input("Enter medicine charges: "))

    patient_expense = consultation_fee + medicine_charges

    print("\n------ Patient Bill ------")
    print(f"Patient Name: {name}")
    print(f"Total Medical Expense: Rs. {patient_expense}")

    total_expenses += patient_expense

    count += 1

print("\n==============================")
print("       HOSPITAL SUMMARY")
print("==============================")
print(f"Total Patients: {number}")
print(f"Total Hospital Expenses: Rs. {total_expenses}")