age = int(input("Enter your age: "))
income = float(input("Enter your monthly income: "))
credit_score = int(input("Enter your credit score: "))

if age >= 18 and income >= 30000 and credit_score >= 700:
    print("**You are eligible for the loan.**")
else:
    print("**You are not eligible for the loan.**")
    print("Reasons for rejection could include:")
    if age < 18:
        print("- Age must be 18 or older.")
    if income < 30000:
        print("- Monthly income must be at least 30,000.")
    if credit_score < 700:
        print("- Credit score must be 700 or higher.")