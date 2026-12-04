number = int(input("Enter an integer: "))
original_number = number

temp = abs(number)
digit_sum = 0
digit_product = 1

if temp == 0:
    digit_product = 0

while temp > 0:
    remainder = temp % 10
    digit_sum += remainder
    digit_product *= remainder
    temp = temp // 10

print("------------------------------")
print(f"Original Number: {original_number}")
print(f"**Sum of digits: {digit_sum}**")
print(f"**Product of digits: {digit_product}**")