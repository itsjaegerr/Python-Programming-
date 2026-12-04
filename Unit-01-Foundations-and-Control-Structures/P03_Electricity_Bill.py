try:
    units = float(input("Enter total electricity units consumed: "))

    if units < 0:
        print("Invalid Input: Units consumed cannot be negative.")
    else:
        fixed_charge = 150.00
        energy_charges = 0.0

        if units <= 100:
            energy_charges = units * 3.50
        elif units <= 300:
            energy_charges = (100 * 3.50) + ((units - 100) * 5.00)
        else:
            energy_charges = (100 * 3.50) + (200 * 5.00) + ((units - 300) * 7.50)

        total_bill = energy_charges + fixed_charge

        print("\n--- Electricity Bill Statement ---")
        print(f"Units Consumed      : {units:.2f} units")
        print(f"Energy Charges      : INR {energy_charges:.2f}")
        print(f"Fixed Meter Charge  : INR {fixed_charge:.2f}")
        print(f"----------------------------------")
        print(f"Total Amount Payable: INR {total_bill:.2f}")

except ValueError:
    print("Error: Please enter a valid numerical value for units.")
