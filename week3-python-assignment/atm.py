print("\n=== ATM WITHDRAWAL SYSTEM ===")

pin = input("Enter PIN: ")

if pin != "4201":
    print("Incorrect PIN. Access denied.")
else:
    balance = 75000
    withdrawn_today = 20000
    daily_limit = 50000

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount")

    elif amount % 500 != 0:
        print("Amount must be multiple of 500")

    elif amount > balance:
        print("Insufficient balance")

    elif withdrawn_today + amount > daily_limit:
        print("Daily limit exceeded")

    else:
        balance -= amount
        print("Withdrawal successful")
        print("Remaining balance:", balance)