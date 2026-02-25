"""Q1. Write a program that asks the user for their name and age, then prints a 
sentence like:Hello Shradha, you are 21 years old!"""
print("Hello Shradha,","You are 21 years old!")

"""Q2. Take two numbers as input from the user and print their sum, difference, 
product, and quotient."""

a = int(input("entre a value of a:"));
b = int(input("entre a value of b:"));
print(f"Sum={a+b}, Difference={a-b}, Product={a*b}, Quotient={a/b}")

"""Q3. Ask the user to enter two integers and one float. Convert them all to floats 
and print their average."""

a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
c = float(input("Enter a float number: "))

# convert integers to float
a = float(a)
b = float(b)

average = (a + b + c) / 3

print(f"Average = {average}")

"""Q10. Take a decimal number as input (like ) and output its: 
45.78 
• integer part - 
45 
• fractional part - 
.78"""
num_str = input("Enter a number: ")

num_int = int(num_str)
num_float = float(num_str)
num_string = str(num_str)

print(f"Integer value: {num_int}, Type: {type(num_int)}")
print(f"Float value: {num_float}, Type: {type(num_float)}")
print(f"String value: {num_string}, Type: {type(num_string)}")

""" Evaluate and print the result of the following expression: 
x = 10 + 3 * 2 ** 2"""

x = (10 + 3) * 2 ** 2
print(x)

"""Q6. Write a program to swap values of two numbers entered by the user."""

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print(f"Before swapping: a = {a}, b = {b}")

temp = a
a = b
b = temp

print(f"After swapping: a = {a}, b = {b}")

"""Q8. Take the radius (r) as user input and print the area. 
Area = π * r2 
Use the formula: 
(value of π = 3.14)"""

r = float(input("Enter the radius: "))

pi = 3.14
area = pi * r ** 2

print(f"Area of the circle = {area}")

"""
Q9. Ask the user for: Principal (P), Rate (R), Time (T). Convert all to and 
compute simple interest: 
SI = (P ∗ R ∗ T )/100
"""
P = float(input("Enter Principal (P): "))
R = float(input("Enter Rate (R): "))
T = float(input("Enter Time (T): "))

SI = (P * R * T) / 100

print(f"Simple Interest = {SI}")
"""
Q10. Take a decimal number as input (like ) and output its: 
45.78 
• integer part - 
45 
• fractional part - 
.78
"""
num = float(input("Enter a decimal number: "))

integer_part = int(num)
fractional_part = num - integer_part

print("Integer part:", integer_part)
print("Fractional part:", fractional_part)
""""""
