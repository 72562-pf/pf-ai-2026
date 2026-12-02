def average(a, b):
    return (a + b) / 2


def double(number):
    return number * 2


try:
    age = int(input("Age: "))
    print("Entered age:", age)
except ValueError:
    print("Invalid input! Please enter a valid integer for age.")


def calculate_grade(mark):
    if mark >= 85:
        return "A"
    elif mark >= 70:
        return "B"
    else:
        return "below B"


students = [("AAj", 88), ("ali", 73), ("ayaan", 62)]

for name, mark in students:
    grade = calculate_grade(mark)
    print(f"{name}: {grade}")
