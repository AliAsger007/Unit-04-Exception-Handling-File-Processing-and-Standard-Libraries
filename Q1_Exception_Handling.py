try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    print("Division:", a / b)
    numbers = [10, 20, 30]
    index = int(input("Enter list index: "))
    print("Element:", numbers[index])
    age = int(input("Enter age: "))
    if age < 18:
        raise ValueError("Age must be at least 18")
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError as e:
    print("Value error:", e)
except IndexError:
    print("Invalid list index")
else:
    print("All operations completed successfully")
finally:
    print("Program finished")
