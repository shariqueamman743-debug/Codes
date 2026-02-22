flavours=["Ginger","out of stock","lemon","Discontinued","tulsi"]

for flavour in flavours:
    if flavour=="out of stock":
        continue
    if flavour=="Discontinued":
        print(f"{flavour} item found")
        break;
    print(f"{flavour} item found")
print("Out side of loop")