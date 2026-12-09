attempt = 0
for i in range(1,4):
    password = int(input("Enter the password of the ATM :"))
    
    attempt+=1

    if password==1234:
        print("correct password")
        break
    elif i==3:
        print("try after 25 minutes")
        break
    else:
        print(f"Wring Password {attempt} left total 3 attempt")
        