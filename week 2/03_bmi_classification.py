weight = float (input("enter weight in kg:"))
height = float (input("enter height in feet:"))
bmi = (weight/height) ** 2
if bmi <25:
    print ("normal")
elif bmi <30:
    print ("average")
else:
    print("overweight")

     
