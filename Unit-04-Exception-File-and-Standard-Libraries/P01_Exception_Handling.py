print("------ DIVISION OPERATION ------")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Please enter valid numerical values.")

else:
    print("Division Result:", result)

finally:
    print("Division operation completed.")


print("\n------ LIST INDEX HANDLING ------")

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter list index: "))
    print("Element at Index:", numbers[index])

except ValueError:
    print("Error: Please enter a valid integer index.")

except IndexError:
    print("Error: List index is out of range.")

else:
    print("List operation completed successfully.")

finally:
    print("List index operation completed.")


print("\n------ AGE VALIDATION ------")

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("Age must be 18 or above.")

    print("You are eligible.")

except ValueError as e:
    print("Error:", e)

finally:
    print("Age verification completed.")