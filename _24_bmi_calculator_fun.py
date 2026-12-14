def bmi (weight,height):
    cal_bmi = weight/(height**2)
    if cal_bmi<18.5:
        print(" patient is under weight")
    elif 18.5<cal_bmi <24.9:
        print(" patient is normal weight ")
    elif 25<cal_bmi<29.9:
        print(" patient is over weight ")
    else :
        print("obese")
    return round(cal_bmi,4)



weight = float(input("Enter the weight of the patient: "))
height = float(input("Enter the height of the patient: "))

result = bmi(weight,height)

print(f"the bmi is {result}")