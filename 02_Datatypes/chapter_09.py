essential_spice={"cardamom","ginger","cinnamom"}
optional_spice={"cloves","ginger","black pepper"}

all_spices=essential_spice | optional_spice

print(f"All Spices : {all_spices}")

common_spices=essential_spice & optional_spice
print(f"All Spices : {common_spices}")

only_in_essential_spices=essential_spice - optional_spice
print(f"Only in essential spices : {only_in_essential_spices}")

print(f"Is 'cloves is in essential spices : {'cloves'in essential_spice}")