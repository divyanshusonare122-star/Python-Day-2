#BMI Calculator with Health Category
# - Take weight and height.
# - Calculate BMI.
# - Use conditions to classify BMI.
# - Display the category.

weight = float(input("Enter the weight of the patient : "))
height = float(input("Enter the height of the patient : "))

bmi = weight/(height**2)

if bmi<18.5:
    print("under weight")
elif bmi<25:
    print("normal weight")
elif bmi<30:
    print("over weight")
else :
    print("obesity")





