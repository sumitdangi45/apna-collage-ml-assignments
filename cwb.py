"""age = int(input("entre your age:"))

if age >= 18:
    print("you can vote")
    print("you can drive")
else:
    print("you can't vote")"""

"""color = input("enter a color: ")

if color == "red":
    print("stop")
elif color == "yellow":
    print("ready")
elif color == "green":
    print("go")
else:
    print("wasted your time")"""

"""nesting"""

"""username = input("entre username:")
password = input("entre your password:")

if (username == "admin" and password == "pass"):
    print("success")
else:
    if (username != "admin"):
        print("wrong username")
    else:
        print("wrong password")
"""
"""Match Case"""

"""color = input("entre a color: ")

match color:
    case "Green":
        print("Go")
    case "yellow":
        print("Ready")
    case "Red":
        print("Stop")
    case _:
        print("Wrong color!")            
"""
""" Loop"""

"""table"""
"""
n = int(input("entre any number:"))

i = 1
while (i <= 10):
    print(f"{n} * {i} = {n * i}")
    i += 1
    """
"""count words"""
"""word = input("entre a word:")
ch = input("entre a ch:")

count = 0

for latter in word:
    if(latter == ch):
        count += 1
print("count of i=", count)        """

"""sum of netural number"""
"""a = int(input("entre a first number:"))
b = int(input("entre a second number:"))
sum = 0
for i in range(a, b):
    sum += i
print("sum=", sum)
"""
"""Function"""

"""def hello(): #function defination
    print("hello")
hello()    #function call
"""
"""def sum(a,b):
    s = a + b
    return s
#function call
print(sum(3, 4))
print(sum(5, 6))
"""
"""Average of three number by Function"""

def cal_avg(a, b, c):
    total = a + b + c
    return total / 3

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Average =", cal_avg(a, b, c))
