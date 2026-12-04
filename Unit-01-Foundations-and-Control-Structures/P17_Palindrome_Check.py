number = int(input("Enter an integer: "))
original_number = number

temp = number
reversed_number = 0

while temp > 0:
    remainder = temp % 10
    reversed_number = (reversed_number * 10) + remainder
    temp = temp // 10

if original_number == reversed_number and original_number >= 0:
    print(f"**{original_number} is a palindrome.**")
else:
    print(f"**{original_number} is not a palindrome.**")