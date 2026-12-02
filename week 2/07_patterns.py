
while True:
    rows = int(input("Enter a positive number of rows: "))
    if rows > 0:
        break
    print("Please enter a number greater than 0.")

print("\n--- Pattern 1 ---")

for r in range(1, rows + 1):
    
    for c in range(1, r + 1):
        print("*", end="")
    print()  


print("\n--- Pattern 2 ---")

for r in range(1, rows + 1):
    
    for c in range(1, (rows - r + 1) + 1):
        print("*", end="")
    print()  

