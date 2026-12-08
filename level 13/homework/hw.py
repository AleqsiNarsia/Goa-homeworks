age = float(input("Enter your age: "))

if age < 18:
    print("You are a minor!")
elif age <= 64:
    print("You are an adult!")
else:
    print("You are a senior!")



number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

if number1 > number2:
    print(number1, "is bigger!")
elif number2 > number1:
    print(number2, "is bigger!")
else:
    print("Numbers are equal!")



num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Division by zero is not allowed!")
else:
    print("Invalid operation!")



temperature = float(input("Enter temperature: "))
weather = input("Enter weather (sunny, rainy, snowy): ")

if temperature > 25 and weather == "sunny":
    print("Perfect weather for a walk!")
elif weather == "rainy" or weather == "snowy":
    print("Bad weather for a walk!")
else:
    print("Normal weather!")



username = input("Enter username: ")
password = input("Enter password: ")
age = int(input("Enter your age: "))

if username == "admin" and password == "Adm1n_123" and age >= 18:
    print("Full access granted!")
elif username == "admin" and password == "Adm1n_123" and age < 18:
    print("Limited access!")
else:
    print("Access denied!")
           






















