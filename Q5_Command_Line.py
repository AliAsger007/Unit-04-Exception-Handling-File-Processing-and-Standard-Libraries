import sys
if len(sys.argv) != 4:
    print('Usage: python Q5_Command_Line.py 10 5 "+"')
else:
    try:
        a = float(sys.argv[1])
        b = float(sys.argv[2])
        op = sys.argv[3]
        if op == "+":
            print("Result:", a + b)
        elif op == "-":
            print("Result:", a - b)
        elif op == "*":
            print("Result:", a * b)
        elif op == "/":
            print("Result:", a / b)
        else:
            print("Invalid operator")
    except ValueError:
        print("Enter valid numbers")
    except ZeroDivisionError:
        print("Cannot divide by zero")
