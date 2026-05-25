print("\n=== ONLINE STORE DISCOUNT SYSTEM ===")

amount = float(input("Enter purchase amount: "))
member = input("Are you a member? (yes/no): ").lower()

discount = 0

if amount < 2000:
    discount = 0
elif amount < 7000:
    discount = 0.07
elif amount < 15000:
    discount = 0.12
else:
    discount = 0.20

final = amount - (amount * discount)

if member == "yes":
    final -= final * 0.05

print("Final bill amount:", round(final, 2))