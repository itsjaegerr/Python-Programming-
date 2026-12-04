try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))

    largest = num1
    if num2 > largest:
        largest = num2
    if num3 > largest:
        largest = num3

    smallest = num1
    if num2 < smallest:
        smallest = num2
    if num3 < smallest:
        smallest = num3

    print("\n--- Comparison Result ---")
    print(f"Largest Number  : {largest}")
    print(f"Smallest Number : {smallest}")

except ValueError:
    print("Error: Please enter valid numerical values.")
