from datetime import datetime
now = datetime.now()
print("Current date and time:", now)
print("Day:", now.day, "Month:", now.month, "Year:", now.year)
d1 = datetime.strptime(input("First date (YYYY-MM-DD): "), "%Y-%m-%d")
d2 = datetime.strptime(input("Second date (YYYY-MM-DD): "), "%Y-%m-%d")
print("Difference in days:", abs((d2 - d1).days))
