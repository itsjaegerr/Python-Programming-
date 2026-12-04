while True:
    print("\n--- MATHEMATICAL APPLICATION MENU ---")
    print("1. Check Prime Number")
    print("2. Check Palindrome Number")
    print("3. Check Armstrong Number")
    print("4. Find Factorial")
    print("5. Generate Fibonacci Series")
    print("6. Exit")
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == "1":
        number = int(input("Enter an integer: "))
        is_prime = True
        if number <= 1:
            is_prime = False
        else:
            for i in range(2, int(number ** 0.5) + 1):
                if number % i == 0:
                    is_prime = False
                    break
        if is_prime:
            print(f"**{number} is a prime number.**")
        else:
            print(f"**{number} is not a prime number.**")
            
    elif choice == "2":
        number = int(input("Enter an integer: "))
        temp = abs(number)
        reversed_number = 0
        while temp > 0:
            remainder = temp % 10
            reversed_number = (reversed_number * 10) + remainder
            temp = temp // 10
        if number == reversed_number and number >= 0:
            print(f"**{number} is a palindrome.**")
        else:
            print(f"**{number} is not a palindrome.**")
            
    elif choice == "3":
        number = int(input("Enter an integer: "))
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
        if number == armstrong_sum and number >= 0:
            print(f"**{number} is an Armstrong number.**")
        else:
            print(f"**{number} is not an Armstrong number.**")
            
    elif choice == "4":
        number = int(input("Enter an integer: "))
        if number < 0:
            print("**Factorial is not defined for negative numbers.**")
        else:
            factorial = 1
            for i in range(1, number + 1):
                factorial *= i
            print(f"**Factorial of {number} is {factorial}**")
            
    elif choice == "5":
        terms = int(input("Enter the number of terms: "))
        if terms <= 0:
            print("**Please enter a positive integer.**")
        else:
            a, b = 0, 1
            print("Fibonacci Series:", end=" ")
            for _ in range(terms):
                print(a, end=" ")
                a, b = b, a + b
            print()
            
    elif choice == "6":
        print("**Exiting the application. Goodbye!**")
        break
        
    else:
        print("**Invalid choice. Please select a valid option between 1 and 6.**")