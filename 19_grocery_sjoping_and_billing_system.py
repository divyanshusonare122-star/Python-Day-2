#  Project 2: Grocery Shopping and Billing System
#  1. Ask how many products the customer wants to purchase.
#  2. Take the name of each product.
#  3. Take the price of each product.
#  4. Store product names in one list.
#  5. Store product prices in another list.
#  6. Calculate the total bill.
#  7. Find the most expensive product.
#  8. Find the cheapest product.
#  9. Calculate the average product price.
#  10. Display all purchased products and their prices.
#  Additional challenge:
#  - Count how many products cost more than ₹100.
#  - Display product prices in descending order.

number_of_product = int(input("Enter the number of poduct user wants to puchase: "))
names =[]
price=[]
chepest_product = []
j=0
for i in range(number_of_product):
    name_of_product = input("Enter the name of the product : ")
    Price_of_the_product = int(input("Enter the price of the product : "))
    names.append(name_of_product)
    price.append(Price_of_the_product)
    if price[i]>100:
        j+=1


total_bill = sum(price)
min_price = min(price)
max_price = max(price)
average_product_price = total_bill/number_of_product 
print(f"Total bill : {total_bill}")
for i in range(number_of_product):
    if price[i] == min_price:
        print(names[i] , price[i],"  chepest product")
    if price[i] == max_price:
        print(names[i],price[i],"  expensive product")
print(f"The average product price : {average_product_price}")

for i in range(number_of_product):
    print(names[i] ," ",price[i] )

print(f"{j}  number of product having price more than 100 ")
price.sort(reverse=True)
print(price)

