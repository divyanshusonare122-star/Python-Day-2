# Level	Exercise
# Easy 1	Create a function that prints your name, age and college.
# Easy 2	Create a function that accepts two numbers and returns their sum.
# Easy 3	Create a function to check whether a number is even or odd.
# Easy 4	Create a function that calculates the square of a number.
# Medium 1	Create a function that calculates the average of three numbers.
# Medium 2	Create a function that finds the largest number in a list.
# Medium 3	Create a function that calculates BMI.
# Advanced 1	Create a student marks management system using functions.

def student(name,age,colledge):
    print(f"name is {name}")
    print(f"the age is {age}")
    print("the colledge ",colledge)

student("divyanshu",33,"ips academy")


def sum (a,b):
    return a+b

result = sum(10,20)
print(f"the sum is {result}")


def identify (a):
    if a/2==0:
        return print("the number is even")
    else:
        return print("the number is odd")

result = identify(5)

print(f"the sum is {result}")      


def square (a):
    return a*a

result = square(4)





def largest(list):
    largest = max(list)
    return largest

list = []
numberr = int(input("Enterr the number of values"))
for i in range(numberr):
    num = int(input("Enterr the number: "))
    list.append(num)
print(list)

result = largest(list)

print(result)