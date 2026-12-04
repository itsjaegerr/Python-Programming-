terms = int(input("Enter the number of terms: "))

if terms <= 0:
    print("**Please enter a positive integer greater than 0.**")
else:
    a, b = 0, 1
    total_sum = 0
    
    print("\nFibonacci Series:")
    for _ in range(terms):
        print(a, end=" ")
        total_sum += a
        a, b = b, a + b
        
    print(f"\n\n**Sum of the generated terms: {total_sum}**")