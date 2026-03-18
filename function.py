# what is function?
# A function is a block of code that runs only when it is called.
# wht use function?

# 1. Avoid repeating code
# 2. Amkes program clean & organized.
# 3. Easy to debug and reuse

# syntax:
# def function_name():
# code
# example:
#def greet():
    #print("Hello world")
    
    #greet()
#---------------------------------------------------------------------------------------------
#function with parameters
# Used to pass values.
#def greet(name):
#    print(f"hello {name}")
#greet()
#greet("masira")
#greet("mansuri")
#--------------------------------------------------------------------------------------------
# function with return value.
# used then we want to send result back.
#def add(a , b):
  #  return a +b
 #   result = add(2,3)
   # print(result)
#--------------------------------------------------------------------------------------------
# task 1 
#create a function  to calculator and return result of multiplication, addtion , substraction, divison .
#def calculator(a,b):
 #   addition(a+b)
  #  substraction(a-b)

# task 2 
#create a function to check if a number is even or odd
# num = int(input("enter a num"))
# def check_even_odd(num):

#     if num% 2 == 0:
#         return "EVEn"
#     else:
#         return "ODD"
#     check_even_odd(4)
#     check_even_odd(7)

 #task 3 
# create a function to find the fCTORIAL OF A NUMBER.   
number = int(input("Enter a number: "))
def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
result = factorial(number)
print(f"The factorial of {number} is {result}.")

#Task 4:
def find_max (a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
    
a = float(input("Enter the first number:"))
b = float(input("Enter the second number:"))
c = float(input("Enter the third number:"))
result = find_max(a,b,c)
print("Maximum of three num is:",result)

#Task 5
#Palindrome 
def palindrome(s):
    if s == s[::-1]:
     return "Palindrome"
    else:
        return"not palindrome"
text = input("enter string: ")
result = palindrome(text)
print("Result:",result)

#Task 6:
#create a function to calculate the area of circle.
import math
def area_of_circle(radius):
    area = math.pi * radius**2
    return area
radius = float(input("enter a number:"))
print(f"Area of the circle:", area_of_circle(radius))