
density = input("Enter traffic density (low, medium, high): ").strip().lower()
emergency_input = input("Is an emergency vehicle present? (yes/no): ").strip().lower()

has_emergency = emergency_input == "yes"

if density == "low":
    green_time = 20
elif density == "medium":
    green_time = 40
elif density == "high":
    green_time = 60
else:
    green_time = None  

if green_time is None:
    print(f"Error: Unrecognized density '{density}'. Please enter low, medium, or high.")
elif has_emergency:
    print("Emergency override: route receives immediate green.")
else:
    print(f"Normal operation: Green-light time set to {green_time} seconds.")
