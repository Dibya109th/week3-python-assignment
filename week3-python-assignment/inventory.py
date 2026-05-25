print("\n=== INVENTORY SYSTEM ===")

stock = {
    "Flour": 4,
    "Rice": 12,
    "Sugar": 2,
    "Milk": 0,
    "Salt": 9
}

for item in stock:
    if stock[item] <= 3:
        print(item, "- CRITICAL LOW STOCK")
    elif stock[item] <= 8:
        print(item, "- LOW STOCK")
    else:
        print(item, "- OK")