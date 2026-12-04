number = int(input("Enter an integer: "))
original_number = number

is_negative = number < 0
number = abs(number)

reversed_number = 0

while number > 0:
    remainder = number % 10
    reversed_number = (reversed_number * 10) + remainder
    number = number // 10

if is_negative:
    reversed_number = -reversed_number

print("------------------------------")
print(f"Original Number: {original_number}")
print(f"**Reversed Number: {reversed_number}**")