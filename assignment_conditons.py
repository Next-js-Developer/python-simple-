#POSITIVE AND NEGATIVE NUMBER   
num = int(input("Enter a number: "))

if num > 0:
    print("Positive")

elif num < 0:
    print("Negative")

else:
    print("Zero")
    
    #2 even or odd
    
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")

else:
    print("Odd")
    #3 Largest of tree numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print("Largest:", a)

elif b >= a and b >= c:
    print("Largest:", b)

else:
    print("Largest:", c)
    
    #4GRADE CALCULATOR
    
marks = int(input("Enter your marks: "))
if marks < 0 or marks > 100:
    print("Invalid Marks")

elif marks >= 90:
    print("Grade A+")

elif marks >= 80:
    print("Grade A")

elif marks >= 70:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

elif marks >= 50:
    print("Grade D")

else:
    print("Fail")
    
    #5 Leap Year Checker
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap Year")

else:
    print("Not a Leap Year")
    
#6 login system
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "1234":
    print("Login Successful")
elif username == "admin":
    print("Wrong Password")
else:
    print("User Not Found")
    #7 electricity bill calculator
    units = int(input("Enter units: "))

bill = 0
if units <= 100:
    bill = units * 10
elif units <= 200:
    bill = 1000 + (units - 100) * 15
else:
    bill = 2500 + (units - 200) * 20
    
print("Total Bill: Rs.", bill)

#8 trian type
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))
if a + b > c and a + c > b and b + c > a:

    if a == b == c:
        print("Equilateral Triangle")

    elif a == b or b == c or a == c:
        print("Isosceles Triangle")

    else:
        print("Scalene Triangle")

else:
    print("Invalid Triangle")
    #9 simple calculator
num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /, %): ")
num2 = float(input("Enter second number: "))
if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        print("Result:", num1 / num2)
elif operator == "%":
    if num2 == 0:
        print("Error: Cannot use modulo with zero")
    else:
        print("Result:", num1 % num2)
else:
    print("Invalid Operator!")