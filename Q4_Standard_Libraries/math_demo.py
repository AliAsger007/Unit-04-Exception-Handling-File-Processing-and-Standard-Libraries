import math
n = float(input("Enter a non-negative number: "))
if n >= 0:
    print("Square root:", math.sqrt(n))
    if n.is_integer():
        print("Factorial:", math.factorial(int(n)))
    else:
        print("Factorial requires an integer")
else:
    print("Square root and factorial require non-negative input")
print("Power:", math.pow(n, 2))
print("Ceiling:", math.ceil(n))
print("Floor:", math.floor(n))
