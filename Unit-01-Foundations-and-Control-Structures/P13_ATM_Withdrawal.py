pin = input("Enter PIN: ")

if pin != "0210":
    print("**Invalid PIN**")
else:
    try:
        balance = float(input("Enter account balance: "))
        amount = float(input("Enter withdrawal amount: "))
        
        if amount <= 0:
            print("**Invalid withdrawal amount**")
        elif amount > balance:
            print("**Insufficient Balance**")
        else:
            balance = balance - amount
            print("**Withdrawal Successful**")
            print(f"Remaining Balance = {balance:.2f}")
            
    except ValueError:
        print("**Error: Please enter numbers for balance and amount.**")