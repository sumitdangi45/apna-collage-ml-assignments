"""Q1. Write a program that takes as input. Using conditional statements, 
calculate the final tax rate based on these rules: 
• If salary < 30,000 → 5% 
• If salary is 30,000–70,000 → 15% 
• If salary > 70,000 → 25%"""
salary = float(input("Enter your salary: "))

if salary < 30000:
    tax_rate = 0.05
elif 30000 <= salary <= 70000:
    tax_rate = 0.15
else:
    tax_rate = 0.25

tax = salary * tax_rate

print("Tax rate:", tax_rate * 100, "%")
print("Tax amount:", tax)

"""Q2. Write a function that takes two integers and and prints all even 
numbers between them (inclusive). """

def print_even(a, b):
    for num in range(a, b + 1):
        if num % 2 == 0:
            print(num)

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print_even(x, y)

"""Q3. Write a function that prints the digits of a number, . 
For eg: , there are 3 digits in it 3, 1 and 2 & we need to print them."""
def print_digits(n):
    n = abs(n)   # handle negative numbers
    
    digits = []
    
    while n > 0:
        digit = n % 10
        digits.append(digit)
        n = n // 10
    
    # digits are collected in reverse order
    for d in reversed(digits):
        print(d)

num = int(input("Enter a number: "))
print_digits(num)

"""
Q4. Write a function to return the count the number of digits in a number"""

def count_digits(n):
    n = abs(n)   # handle negative numbers
    
    if n == 0:
        return 1   # special case
    
    count = 0
    
    while n > 0:
        n = n // 10
        count += 1
    
    return count


num = int(input("Enter a number: "))
print("Number of digits:", count_digits(num))

""" 
Q5. Write a function to return the sum of digits of a number, . """

def sum_of_digits(n):
    n = abs(n)   # handle negative numbers
    total = 0
    
    while n > 0:
        digit = n % 10
        total += digit
        n = n // 10
    
    return total


num = int(input("Enter a number: "))
print("Sum of digits:", sum_of_digits(num))
"""
Q6. Write a program to print all numbers from 1 to 100 that are divisible by both 3 
and 5. """
def print_divisible():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print(i)

print_divisible()
"""Q7. Design a program to continuously input a number from user & print if it is 
positive or negative until the user enters “Quit”."""
def check_numbers():
    while True:
        user_input = input("Enter a number (or type Quit to stop): ")
        
        if user_input.lower() == "quit":
            print("Program stopped.")
            break
        
        num = float(user_input)
        
        if num > 0:
            print("Positive number")
        elif num < 0:
            print("Negative number")
        else:
            print("Zero")

check_numbers()
"""Q8. Letʼs create a Simple Calculator that performs arithmetic operations. Create 
a function calculator(a, b, operation) that performs addition, subtraction, 
multiplication, or division based on the operation parameter. 
[ 
operation 
parameter can have values , , & ."""
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Error: Division by zero"
        return a / b
    else:
        return "Invalid operation"


# user input
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operation (+, -, *, /): ")

result = calculator(a, b, op)
print("Result:", result)

"""Q9. Write a function 
is_prime(n) 
‘-’ 
'*’ 
True 
‘/’ 
n 
that returns if is a prime number and 
False 
[Hint - 
otherwise, using a loop. 
1. We only check prime for 2 or numbers greater than 2. is the smallest 
prime number. 
2. 
n 
9 
7 
• 
• 
2 
A non-Prime number, , will always get divided by atleast one number in 
range [2, n-1]. 
Eg - For number weʼll check in range (2, 8) & itʼll get divided by 3. So is 
non-prime & weʼll return false for it. 
For number weʼll check in range (2, 6) & it wonʼt get divided by any. So 
is prime & weʼll return true for it. ] 
9 
7 """

def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True


num = int(input("Enter a number: "))
print(is_prime(num))

"""Q10. Letʼs create a “Number Guessing Game”. Given a secret number (already 
decided by you), write a program that asks the user to guess it and prints: 
"Too high" 
"Too low" 
if the guess is above the number 
if the guess is below 
• 
"Correct!" 
if the guess matches"""

def guessing_game():
    secret = 42
    attempts = 5
    
    while attempts > 0:
        guess = int(input("Guess the number: "))
        
        if guess == secret:
            print("Correct!")
            return
        elif guess > secret:
            print("Too high")
        else:
            print("Too low")
        
        attempts -= 1
        print("Attempts left:", attempts)
    
    print("Game over. The number was", secret)

guessing_game()