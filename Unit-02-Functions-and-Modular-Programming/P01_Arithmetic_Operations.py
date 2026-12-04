def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not allowed"


def calculate(a, b, operation="addition"):

    if operation == "addition":
        return addition(a, b)

    elif operation == "subtraction":
        return subtraction(a, b)

    elif operation == "multiplication":
        return multiplication(a, b)

    elif operation == "division":
        return division(a, b)

    else:
        return "Invalid operation"


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))


print("\nAddition:", addition(num1, num2))

print("Subtraction:", subtraction(a=num1, b=num2))
print("Multiplication:", multiplication(a=num1, b=num2))
print("Division:", division(a=num1, b=num2))

print("\nDefault Operation:", calculate(num1, num2))

print("Selected Operation:",
      calculate(num1, num2, operation="multiplication"))