staff=[("amit",16),("raj",15),("roy",14)]

for name,age in staff:
    if age<=18:
        print(f"{name} is elgible")
        break
else:
    print("No is Eligible")