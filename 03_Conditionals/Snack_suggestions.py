snack=input("Enter your preffred snack: ").lower()
print(f"User said : {snack}")

if snack=="cookies" or snack=="samosa":
    print(f"Order confirmed {snack}")
else:
    print(f"Sorry, we don't have {snack} in our menu. Please choose either cookies or samosa.")
