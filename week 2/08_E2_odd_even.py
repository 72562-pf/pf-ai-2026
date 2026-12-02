
even_numbers = []
odd_numbers = []


for num in range(1, 51):
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

# Display the final separated lists
print("Even Numbers (1-50):")
print(even_numbers)

print("\nOdd Numbers (1-50):")
print(odd_numbers)
