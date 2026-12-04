from pathlib import Path
name = input("Enter file name (Enter for student.txt): ").strip() or "student.txt"
path = Path(__file__).parent / name
file = None
try:
    file = open(path, "r", encoding="utf-8")
    print("Name:", file.name, "Mode:", file.mode)
    print("read():", file.read())
    print("Position:", file.tell())
    file.seek(0)
    print("readline():", file.readline())
    file.seek(0)
    print("readlines():", file.readlines())
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("Permission denied")
else:
    print("File read successfully")
finally:
    if file is not None:
        file.close()
    print("File operation finished")
