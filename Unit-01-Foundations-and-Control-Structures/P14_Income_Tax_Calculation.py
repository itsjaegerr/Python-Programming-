income = float(input("Enter your annual income: "))
tax = 0.0

if income <= 300000:
    tax = 0.0
elif income <= 600000:
    tax = (income - 300000) * 0.05
elif income <= 900000:
    tax = (300000 * 0.05) + (income - 600000) * 0.10
else:
    tax = (300000 * 0.05) + (300000 * 0.10) + (income - 900000) * 0.20

print("------------------------------")
print(f"\nAnnual Income: {income:,.2f}")
print(f"**Total Tax Payable: {tax:,.2f}**")