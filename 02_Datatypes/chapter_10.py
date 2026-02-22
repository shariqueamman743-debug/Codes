chai_order=dict(type="Masala Chai",size="Large",sugar=2)
print(f"Chai Order : {chai_order}")

chai_recipe={}
chai_recipe["base"]="black tea"
chai_recipe["liquid"]="milk"
print(f"Base : {chai_recipe['base']}")
print(f"Base : {chai_recipe['liquid']}")
print(f"Base : {chai_recipe}")
  
del chai_recipe["liquid"]
print(f"Base : {chai_recipe}")

print(f"Is sugar in order? {'sugar' in chai_order}")

chai_order={"Type":"Ginger chai","Size":"Medium","Sugar":1}
print(f"Order details(Keys) : {chai_order.keys()}")
print(f"Order details(values) : {chai_order.values()}")
print(f"Order details(items) : {chai_order.items()}")

last_item=chai_order.popitem()
print(f"Last Item : {last_item}")

extra_spices={"cardamom":"crushed","ginger":"sliced"}
chai_recipe.update(extra_spices)
print(f"Updated Items : {chai_recipe}")

customer_note=chai_order.get("note","No Note")
print(f"Customer note : {customer_note}")