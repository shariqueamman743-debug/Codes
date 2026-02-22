names=["shariq","nandan","manjesh"]

amount=["100","150","200"]

for itm in zip(names,amount):
    print(f"{itm}")

for name,amt in zip(names,amount):
    print(f"{name} : {amt}")