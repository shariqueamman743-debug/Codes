is_boiling=True
str_count=5
total_actions=str_count+is_boiling
print(f"Total actions{total_actions}")

milk_present=0
print(f"Is there milk?{bool(milk_present)}")

water_added=True
tea_added=False

can_served=water_added and tea_added
print(f"can serve chai?{can_served}")