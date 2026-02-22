size=input("Enter the size of your chai : ").lower()

if size=="small":
    print(f"Price of {size} chai is 10")
elif size=="medium":
    print(f"Price of {size} chai is 15")
elif size=="large":
    print(f"Price of {size} chai is 20")
else:
    print("Invalid size. Please choose either small, medium, or large.")