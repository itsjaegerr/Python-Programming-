lower = int(input("Enter the lower bound of the range: "))
upper = int(input("Enter the upper bound of the range: "))

prime_count = 0

print(f"\nPrime numbers between {lower} and {upper} are:")

for number in range(lower, upper + 1):
    if number <= 1:
        continue
        
    is_prime = True
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break
            
    if is_prime:
        print(number, end=" ")
        prime_count += 1

print(f"\n\n**Total number of prime numbers found: {prime_count}**")