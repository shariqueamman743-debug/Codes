ingridients=["water","milk","black tea"]
print(f"Ingridients are: {ingridients}")

ingridients.append("sugar")
print(f"Ingridients are: {ingridients}")

ingridients.remove("water")
print(f"Ingridients are: {ingridients}")

spice_options=["ginger","cardamom"]
chai_ingridients=["water","milk"]
print(f"Chai Ingridients are:{chai_ingridients}")

chai_ingridients.extend(spice_options)
print(f"Chai Ingridients are:{chai_ingridients}")

chai_ingridients.insert(2,"black tea")
print(f"Chai Ingridients are:{chai_ingridients}")

last_added=chai_ingridients.pop()
print(f"{last_added}")

print(f"Chai Ingridients are:{chai_ingridients}")

chai_ingridients.reverse()
print(f"Chai Ingridients are:{chai_ingridients}")

chai_ingridients.sort()
print(f"Chai Ingridients are:{chai_ingridients}")

#Operator Overloading

base_liquid=["water","milk"]
extra_flavour=["ginger"]
full_liquid_mix=base_liquid+extra_flavour
print(f"liquid mix : {full_liquid_mix}")

strong_brew=["black tea"]*3
print(f"Strong brew : {strong_brew}")

strong_brew=["black tea","water"]*3
print(f"Strong brew : {strong_brew}")

raw_spice_data=bytearray(b"CINNAMON")
raw_spice_data=raw_spice_data.replace(b"CINNA",b"CARD")
print(f"Bytes : {raw_spice_data}")