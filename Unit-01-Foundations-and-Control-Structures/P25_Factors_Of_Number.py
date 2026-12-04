number = int(input("Enter an integer: "))
target = abs(number)

factor_count = 0

print(f"\nFactors of {number} are:")

if target == 0:
    print("**Every non-zero integer is a factor of 0 (Infinite factors).**")
else:
    for i in range(1, target + 1):
        if target % i == 0:
            if number < 0:
                print(f"{i}, -{i}", end="  ")
                factor_count += 2
            else:
                print(i, end=" ")
                factor_count += 1

    print(f"\n\n**Total number of factors found: {factor_count}**")