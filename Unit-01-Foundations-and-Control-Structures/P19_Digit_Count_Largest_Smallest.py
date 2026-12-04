number = int(input("Enter an integer: "))
original_number = number

temp = abs(number)

if temp == 0:
    count = 1
    largest = 0
    smallest = 0
else:
    count = 0
    largest = 0
    smallest = 9

while temp > 0:
    digit = temp % 10
    count += 1
    
    if digit > largest:
        largest = digit
        
    if digit < smallest:
        smallest = digit
        
    temp = temp // 10

print("------------------------------")
print(f"Original Number: {original_number}")
print(f"**Number of digits: {count}**")
print(f"**Largest digit: {largest}**")
print(f"**Smallest digit: {smallest}**")