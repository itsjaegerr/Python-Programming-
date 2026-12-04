usage = float(input("Enter your monthly data usage in GB: "))
bill = 0.0

if usage <= 10:
    bill = 500.0
elif usage <= 30:
    bill = 500.0 + (usage - 10) * 50.0
else:
    bill = 500.0 + (20 * 50.0) + (usage - 30) * 100.0

print("------------------------------")
print(f"\nTotal Data Used: {usage:.2f} GB")
print(f"**Total Bill Amount: {bill:.2f}**")