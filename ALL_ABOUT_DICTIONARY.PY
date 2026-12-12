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

# Setdefault()