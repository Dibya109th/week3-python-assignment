print("\n=== TAXI FARE CALCULATOR ===")

distance = float(input("Enter distance (km): "))
hour = int(input("Enter time (0-23): "))

fare = 120

if distance <= 3:
    fare = 120
elif distance <= 10:
    fare = 120 + (distance - 3) * 30
else:
    fare = 120 + (7 * 30) + (distance - 10) * 25

if hour >= 22 or hour < 5:
    fare *= 1.12

print("Total fare:", round(fare, 2))