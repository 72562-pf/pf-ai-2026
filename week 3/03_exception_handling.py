try:
    age = int(input("Enter your age: "))
    print(f"Your age is {age}.")
except ValueError:
    print("Invalid input. Please enter a whole number.")


try:
    """Return the arithmetic mean of a non-empty marks list.
 Args:
 marks: Numeric marks to average.
 Returns:
 The arithmetic mean of the supplied marks.
 """
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
    print(f"Result: {result}")
except ValueError:
    print("Invalid input. Please enter valid numeric values.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
