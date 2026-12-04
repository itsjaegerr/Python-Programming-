import sys

print("------ COMMAND-LINE CALCULATOR ------")

if len(sys.argv) != 4:
    print("Usage: python P05_Command_Line_Arguments.py <number1> <operator> <number2>")
else:
    try:
        num1 = float(sys.argv[1])
        operator = sys.argv[2]
        num2 = float(sys.argv[3])

        if operator == "+":
            result = num1 + num2

        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                sys.exit()

            result = num1 / num2

        else:
            print("Invalid operator. Please use +, -, * or /.")
            sys.exit()

        print("First Number:", num1)
        print("Operator:", operator)
        print("Second Number:", num2)
        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numerical values.")