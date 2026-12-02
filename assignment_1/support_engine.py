def read_float(prompt, minimum, maximum):
    """Read and return a valid floating-point value within a specified range."""
    while True:
        user_input = input(prompt)
        try:
            value = float(user_input)
            if minimum <= value <= maximum:
                return value
           
            print(f"Invalid entry. Please enter a value between {minimum} and {maximum}.")
               
        except ValueError:
            print("Invalid entry. Please enter a valid numerical float.")


def read_int(prompt, minimum):
    """Read and return a valid integer value at or above a minimum threshold."""
    while True:
        user_input = input(prompt)
        try:
            value = int(user_input)
            if value >= minimum:
                return value
            print(f"Invalid entry. Please enter an integer greater than or equal to {minimum}.")
        except ValueError:
            print("Invalid entry. Please enter a valid integer.")


def classify_support(attendance, assignment_average, missed_submissions):
    """Return the student support-priority category based on performance criteria."""
    # Priority 1: High priority
    if attendance < 60 or missed_submissions >= 4:
        return "High priority"

    # Priority 2: Moderate priority
    if attendance < 75 or assignment_average < 60 or missed_submissions >= 2:
        return "Moderate priority"

    # Priority 3: Routine monitoring
    return "Routine monitoring"


def format_message(category):
    """Return an advisory message for the specified support category."""
    if category == "High priority":
        return "Immediate academic support is recommended."
    if category == "Moderate priority":
        return "Monitor progress and provide targeted guidance."
    if category == "Routine monitoring":
        return "Continue routine monitoring."
    return "Unknown category."


def main():
    """Run the student support rule engine interactive program."""
    print("=== Student Support Rule Engine ===")
    
    # Collect and validate inputs
    attendance = read_float("Attendance percentage: ", 0, 100)
    assignment_average = read_float("Assignment average: ", 0, 100)
    missed_submissions = read_int("Missed submissions: ", 0)

    # Rule application and response formatting
    category = classify_support(attendance, assignment_average, missed_submissions)
    advisory = format_message(category)

    # Output results
    print(f"\nSupport category: {category}")
    print(f"Advisory: {advisory}")


if __name__ == "__main__":
    main()