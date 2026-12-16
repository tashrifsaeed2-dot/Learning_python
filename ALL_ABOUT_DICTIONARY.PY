profile = {"name": "Asha", "age": 20} # accessing a dictionary

print(f"Acessing using []: {profile["age"]}")
print(f"But if the key doees not exist then Acessing using [] will show error: {profile["city"]}")
print(f"Its always safe to  use. get() for acessing an item from dictionary. Because if the key dosent exist it dosen't throw any erroe. It just says 'N/A' . Example: {profile["country"]}")

# Update an existing key
profile["age"] = 21
print(f"Aft er updating the age: {profile}")

#  Add a branf-new key ident ical syntax
profile["city"] = "Barishal"
print(f"After adding a new key: {profile}")

# Setdefault(): add only if the key is missing, otherwise leave it alone
profile.setdefault("age", 99)
profile.setdefault("country", "BD")

print(profile)

inventory = {"apple": 10, "bananas": 5, "cherries": 0}
# del remove by key, raises Keyerror if missing
del inventory["cherries"]

# pop(key default)- removes AND returns the value; safe with default
removed_qty = inventory.pop("bananas", 0)
print(removed_qty)
print(inventory)
# popitem() -REMOVES ASND INSERTS THE LAST INSERTED (KEY, VALUE) PAIR   
last_pair = inventory.popitem()
print(last_pair)

# clear()_ empties the dictionary entirely
inventory.clear()
print(inventory)