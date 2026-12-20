"LOOPS IN PYTHON"

# "While Loop" :

# 1st Program -

# count = 1
# while count <= 5:
#     print("Hello, World!")
#     count += 1
# print(count)

# 2nd Program -

# i = 1
# while i <= 10:
#     print("Mustak")
#     i += 1

# 3rd Program -

# var = 1
# while var <= 3:
#     print("MK", var)

# var += 1
# print("Loop Ended")

# 4th Program - Reverse print the loop ?

# i = 5
# while i >= 1:
#     print(i)
#     i -= 1
# print("Loop end!")

# Question 1 - Print number from 1 to 100 ? 

# i = 1
# while i <= 100:
#     print(i)

#     i = i + 1

# Question 2 - Print number from 100 to 1 ?

# i = 100
# while i >= 1:
#     print(i)

#     i = i - 1

# Question 3 - Print the multiplication table of a number n ?

# n = 4
# i = 1
# while i <= 10:
#     print(n * i)

#     i = i + 1

# Same Problem -

# n = int(input("Enter your multiplication number = "))

# i = 1
# while i <= 10:
#     print(n * i)
# i = i + 1

# Question 4 - Print the elements of the following list using a loop ?
 
# list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# print(list[0])
# print(list[1])
# print(list[2])
# print(list[3])
# print(list[4])
# print(list[5])
# print(list[6])
# print(list[7])
# print(list[8])
# print(list[9])

# Same problem - Using Loop ?

# num = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# idx = 0 
# while idx < len(num):
#     print(num[idx])
#     idx += 1

# Same problem -

# heroes = ["Ironman", "Hulk", "Superman", "Spiderman", "Wanda", "Thor", "Dr.Strange"]

# idx = 0
# while idx < len(heroes):
#     print(heroes[idx])
#     idx += 1

# Question 5 - Search for a number x in this tuple using loop ?

# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# var = num[3]
# print(var)

# Same problem - Using Loop ?

# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x = 100

# idx = 0
# while idx < len(num):
#     if(num[idx] == x):
#         print("Found that!", idx)
#     idx += 1


#  "Break & Continue" -

# 5th Program -

# i = 1
# while i <= 5:
#     print(i)
#     if(i == 3):
#         break
#     i += 1

# 8th Program -

# num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x = 16

# idx = 0
# while idx < len(num):
#     if(num[idx] == x):
#         print("Found that!", "Index =",idx)
#         break
#     else:
#         print("Finding")
#     idx += 1

# 7th Program -

# i = 0
# while i <= 5:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1

# 9th Program - Print odd number ??

# i = 1
# while i <= 10:
#     if(i % 2 == 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

# 10th Program - Print even number ??

# i = 1
# while i <= 10:
#     if(i % 2 != 0):
#         i += 1
#         continue
#     print(i)
#     i += 1

# 11th Program - // "for" Loops //

# nums = [1, 2, 3, 4, 5]

# for val in nums:
#     print(val)

# Same Program -

# val = (1, 3, 9, 0)

# for element in val:
#     print(element) 

# Same Program -

# veggies = ["Potato", "Onion", "Cucumber", "Ladyfinger"]

# for iteam in veggies:
#     print(iteam)

# Same Program -

# str = "MustakKhan"

# for char in str:
#     print(char)

# 12th Program -

# num = [1, 2, 3, 4, 5, 6]

# for val in num:
#     print(val)
# else:
#     print("End!")

# Question 1 - Print the elements of the following list using a 'for' loop ??

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# for element in nums:
#     print(element)
# else:
#     print("Line Ended!")


# Question 2 - Search for a number x in this tuple using 'for' loop ?

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x = 16

# idx = 0
# for iteam in nums:
#     if(iteam == x):
#         print("Found Index",idx)
#     idx += 1


# Use of "range()" function -

# seq = range(10)

# print(seq[7])
# print(seq[9])

# 13th Program -

# seq = range(7)

# for iteam in seq:
#     print(iteam)    # O/P = 0 to 6

# 14th Program -

# for i in range(6):   # range(stop)
#     print(i)

# for i in range(2,10):   # range(start,stop)
#     print(i)

# for i in range(2,10,2):   # range(start,stop,step)
#     print(i)

# 15th Program -



# Question 1 - Print numbers from 1 to 100 ??

# nums = range(101)

# for iteam in nums:
#     print(iteam)

# Question 2 - Print numbers from 100 to 1 ??

# nums = range(100, 0, -1)

# for element in nums:
#     print(element)

# Question 3 - Print the multiplication table of a number n ??

# num = int(input("Enter your number = "))

# for iteam in range(1, 11):
#     print(num * iteam)

# Same problem -

# n = int(input("Enter your number = "))

# var = range(1, 11)
# for i in var:
#     print(n * i)


# Use of 'pass' statement - It means null statement/future code.

# for i in range(8):
#     pass

# print("End")


# Question 4 - WAP to find the sum of first n numbers ??

# n = 7

# sum = 0
# for i in range(1, n+1):
#     sum += i

# print("Total number =",sum)

# Same problem - Using 'while loop' -

# n = 7
# sum = 0

# idx = 0
# while idx <= n:
#     sum += idx
#     idx += 1

# print("Total number = ",sum)


# Question 5 - WAP to find the factorial of first n numbers ??

# n = 5
# fact = 1

# for i in range(1, n+1):
#     fact *= i

# print("Factorial = ",fact)

# Same problem - Using 'while loop' -

n = 5
fact = 1

idx = 1
while idx <= n:
    fact *= idx
    idx += 1

print("Total number = ",fact)