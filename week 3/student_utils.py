def calculate_grade(marks):
    if marks >= 85:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def calculate_average(marks):
    """Return the arithmetic mean of a non-empty marks list.
     Args:
      marks: Numeric marks to average.
     Returns:
    The arithmetic mean of the supplied marks.
    """
    return sum(marks) / len(marks)


def format_summary(name, average, grade):
    return f"{name} has an average of {average:.2f} and a grade of {grade}"
