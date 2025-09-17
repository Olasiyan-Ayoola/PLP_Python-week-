# A simple calculator program in Python

# Ask the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Ask the user for the operation
operation = input("Enter the operation (+, -, *, /): ")

# Perform the calculation using if statements
if operation == "+":
    result = num1 + num2
    print(num1, "+", num2, "=", result)

elif operation == "-":
    result = num1 - num2
    print(num1, "-", num2, "=", result)

elif operation == "*":
    result = num1 * num2
    print(num1, "*", num2, "=", result)

elif operation == "/":
    if num2 != 0:  # to avoid division by zero
        result = num1 / num2
        print(num1, "/", num2, "=", result)
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid operation entered!")
