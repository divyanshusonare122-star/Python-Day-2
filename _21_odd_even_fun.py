
def identify (a):
    if a/2==0:
        return print("the number is even")
    else:
        return print("the number is odd")
num = int(input("Enter the number: "))
result = identify(num)

print(f"the sum is {result}")