import numpy as np

data = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160],
])

# 1. First row
first_row = data[0, :]

# 2. Last column
last_col = data[:, -1]

# 3. Middle 2x2 block
middle_2x2 = data[1:3, 1:3]

# 4. Every second row (row index 0 and 2)
every_second_row = data[::2, :]

# 5. Values greater than 75
greater_than_75 = data[data > 75]

# 6. Values divisible by 20
divisible_by_20 = data[data % 20 == 0]

print("First row:", first_row)
print("Last column:", last_col)     
print("Middle 2x2 block:", middle_2x2)
print("Every second row:", every_second_row)
print("Values greater than 75:", greater_than_75)
print("Values divisible by 20:", divisible_by_20)   