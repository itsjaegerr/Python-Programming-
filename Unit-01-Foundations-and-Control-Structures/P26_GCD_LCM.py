num1 = int(input("Enter the first positive integer: "))
num2 = int(input("Enter the second positive integer: "))

a = num1
b = num2

while b != 0:
    remainder = a % b
    a = b
    b = remainder

gcd = a
lcm = (num1 * num2) // gcd

print(f"\nGCD of {num1} and {num2} is: **{gcd}**")
print(f"LCM of {num1} and {num2} is: **{lcm}**")