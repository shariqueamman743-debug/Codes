chai_type="Ginger Chai"
customer_name="Priya"
print(f"Order For {customer_name} : {chai_type} please")

chai_description="Aromatic and Bold"
print(f"First Word : {chai_description[0:8]}")
print(f"First Word : {chai_description[0:8:2]}")
print(f"First Word : {chai_description[:8]}")
print(f"Last Word : {chai_description[12:]}")

label_text="Chai Spécial"
encoded_label=label_text.encode("utf-8")

print(f"Non Encoded label:{label_text}")
print(f"Encoded label:{encoded_label}")

decoded_label=encoded_label.decode("utf-8")
print(f"Decoded label:{decoded_label}")

sugar_levels=[1,2,3,4,5]
print(f"Maximum sugar level: {max(sugar_levels)}")
print(f"Minimum sugar level: {min(sugar_levels)}")