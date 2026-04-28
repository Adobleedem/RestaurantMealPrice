weight = float(input("Enter your weight: "))


if weight <= 50:
    cost = 'Meal is free'
elif 50 < weight <= 100:
    cost = 60
else:
    weight > 100
    cost = 140 + (weight - 80) *4

print(cost)