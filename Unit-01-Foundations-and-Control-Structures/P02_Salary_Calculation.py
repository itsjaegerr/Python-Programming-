try:
    basic_salary = float(input("Enter Employee's Basic Salary: "))

    if basic_salary < 0:
        print("Invalid Input: Salary cannot be a negative amount.")
    else:
        da = 0.40 * basic_salary        
        hra = 0.20 * basic_salary         
        
        gross_salary = basic_salary + da + hra
        
        tax_deduction = 0.10 * gross_salary  
        net_salary = gross_salary - tax_deduction

        print("\n--- Employee Salary Statement ---")
        print(f"Basic Salary   : INR {basic_salary:.2f}")
        print(f"DA (40%)       : INR {da:.2f}")
        print(f"HRA (20%)      : INR {hra:.2f}")
        print(f"---------------------------------")
        print(f"Gross Salary   : INR {gross_salary:.2f}")
        print(f"Tax (10%)      : INR {tax_deduction:.2f}")
        print(f"---------------------------------")
        print(f"Net Salary     : INR {net_salary:.2f}")

except ValueError:
    print("Error: Please enter a valid numerical value for the salary.")
