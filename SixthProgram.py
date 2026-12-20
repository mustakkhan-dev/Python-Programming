"Functions & Recursion"

# 1st Program -

# `def sum(a, b):
#     s = a + b
#     return s
# print(sum(2, 3))

# print(sum(19,20))

# 2nd Program -

# def cal_sum(a,b):
#     return a + b

# sum = cal_sum(1, 8)
# print(sum)

# 3rd Program -

# def print_hello():
#     print("Hello!")

# print_hello()
# print_hello()

# 4th Program - Average of 3 number ?

# def avg_num(a,b,c):
#     sum = a + b + c
#     avg = sum / 3
#     print(avg)
#     return avg

# avg_num(1,2,3)

# 5th Program - Use of '( end="" )' parameter -

# print("Mustak",end=" ")
# print("Khan")

# print("Python",end="-")
# print("Java",end="-")
# print("C++",end="-")
# print("React")

# 6th Program -

# def cal_prod(a,b=2):
#     print(a*b)
#     return a*b

# cal_prod(1)

# def cal_prod(a=1,b=1):
#     print(a*b)
#     return a*b

# cal_prod()

# def cal_prod(a=2,b=4):
#     print(a*b)
#     return a*b

# cal_prod()

# 7th Program - Use of '( sep="" )' parameter -

# print("Mustak","Khan",sep="-")

# print("Apple","Banana","Cherry", sep=",")


# Use of (end="") & (sep="") together -

# print("Mustak","Khan",sep="-",end="!")

# 8th Program -

# Question 1 - WAF to print the length of a list ??

# fruits = ["Apple","Banana","Guava","Watermelon","Orange"]
# vegies = ["Ladyfingers","Potato","Onion","Brinjal","Cucumber"]

# def fruit_name(list):
#     print(len(list))

# fruit_name(vegies)
# fruit_name(fruits)

# Question 2 - WAF to print the elements of a list in a single line ?

# fruits = ["Apple","Banana","Watermelon","Grapes","Dates","Mango"]

# def fruit_name(list):
#     for item in list:
#         print(item, end=" ")

# fruit_name(fruits)

# Question 3 - WAF to find the factorial of n ?

# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# Same program -

# def cal_fact(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact *= i
#     print(fact)

# cal_fact(5)

# Question 4 - WAF to convert USD to INR ?

# n = int(input("Enter your USD money = "))

# var = (83 * n)
# print(var,"INR")

# Same program -

# def inr_convert(usd_val):
#     inr_val = (83 * usd_val)
#     print(usd_val, "USD =", inr_val, "INR")

# inr_convert(7)

# Question 5 - WAF take number as an input and check even or odd ??

# a = int(input("enter your value = "))
# def checker(a):
#     if(a%2==0):
#         print("this is 'EVEN' number")
#     else:
#         print("this is 'ODD' number")

# checker(a)

# 9th Program -

