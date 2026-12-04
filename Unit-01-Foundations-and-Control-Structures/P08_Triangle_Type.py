side1 = float(input("Enter the length of the first side: "))
side2 = float(input("Enter the length of the second side: "))
side3 = float(input("Enter the length of the third side: "))

if (side1 + side2 > side3) and (side1 + side3 > side2) and (side2 + side3 > side1):
    print("\nThe given sides form a **valid** triangle.")
    
    if side1 == side2 == side3:
        print("Classification: **Equilateral Triangle** (All sides are equal)")
    elif side1 == side2 or side2 == side3 or side1 == side3:
        print("Classification: **Isosceles Triangle** (Two sides are equal)")
    else:
        print("Classification: **Scalene Triangle** (All sides are different)")
        
else:
    print("\nThe given sides **do not** form a valid triangle.")
    print("Reason: The sum of any two sides must be strictly greater than the third side.")