number = int(input("Enter an integer: "))
original_number = number

temp = abs(number)
num_digits = 0

while temp > 0:
    num_digits += 1
    temp = temp // 10

temp = abs(number)
armstrong_sum = 0

while temp > 0:
    digit = temp % 10
    armstrong_sum += digit ** num_digits
    temp = temp // 10

if original_number == armstrong_sum and original_number >= 0:
    print(f"**{original_number} is an Armstrong number.**")
else:
    print(f"**{original_number} is not an Armstrong number.**")