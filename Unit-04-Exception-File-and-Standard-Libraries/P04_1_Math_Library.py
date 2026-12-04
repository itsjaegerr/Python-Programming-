import math

number = float(input("Enter a number: "))

print("\n------ MATH LIBRARY OPERATIONS ------")

print("Square Root:", math.sqrt(number))

if number >= 0 and number.is_integer():
    print("Factorial:", math.factorial(int(number)))
else:
    print("Factorial: Not possible for this number.")

power = float(input("\nEnter power: "))
print("Power:", math.pow(number, power))

print("Ceiling Value:", math.ceil(number))

print("Floor Value:", math.floor(number))