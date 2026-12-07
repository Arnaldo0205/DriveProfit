from math import isfinite

print("==============================")
print("Welcome to DriveProfit!")
print("==============================")

print("Track your delivery earnings and expenses.")

try:
    earnings = float(input("Enter total earnings: "))
    fuel_expenses = float(input("Enter fuel expenses: "))
    hours_worked = float(input("Enter hours worked: "))
    miles_driven = float(input("Enter miles driven: "))
except ValueError:
    print("Error: Please enter valid numeric values.")
    exit()

if not all(isfinite(value) for value in (earnings, fuel_expenses, hours_worked, miles_driven)):
    print("Error: Please enter finite numeric values.")
    exit()

if hours_worked <= 0:
    print("Error: Hours worked must be greater than zero.")
    exit()
elif earnings <= 0:
    print("Error: earnings must be greater than zero.")
    exit()
elif fuel_expenses< 0:
    print("Error: fuel expenses can't be negative.")
    exit()
elif miles_driven<= 0:
    print("Error: Miles driven must be greater than zero.")
    exit()

profit = earnings - fuel_expenses
hourly_profit = profit / hours_worked
earnings_per_mile = earnings / miles_driven
profit_margin = (profit / earnings) * 100

print("==============================")
print("DELIVERY SESSION SUMMARY")
print("==============================")

print(f"Total earnings: ${earnings:.2f}")
print(f"Fuel expenses: ${fuel_expenses:.2f}")
print(f"Hours worked: {hours_worked:.1f} hrs")
print(f"Miles driven: {miles_driven:.1f} mi")

print(f"Profit after fuel: ${profit:.2f}")
print(f"Hourly profit after fuel: ${hourly_profit:.2f} /hr")
print(f"Gross earnings per mile: ${earnings_per_mile:.2f} /mi")
print(f"Profit margin after fuel: {profit_margin:.1f} %")
