
marks = [78, 65, 92, 85, 48, 91]


passing_marks = []
failing_marks = []

for mark in marks:
    if mark >= 50:
        passing_marks.append(mark)
    else:
        failing_marks.append(mark)

total_sum = 0
for mark in marks:
    total_sum += mark

class_average = total_sum / len(marks)

highest = marks[0]
lowest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark
    if mark < lowest:
        lowest = mark

print(f"Passing: {passing_marks} • Failing: {failing_marks} • Average: {class_average:.1f} • Highest: {highest} • Lowest: {lowest}")
