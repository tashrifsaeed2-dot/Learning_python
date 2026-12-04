"""A. Updating Element"""
fares = [30, 40, 50]
fares [1] = 60
print("Updated fares:", fares)

# B. Concatation (+) Reptation (-)
dhaka_buses = ["Radia", "Turag"]
ctg_buses = ["Metro Provati"]
all_buses = dhaka_buses + ctg_buses
zeros = [0] * 3
print("All buses:", all_buses)
print("Zeros:", zeros)

# C. Membership testing
districts = {"Dhaka", "Chattogram","Sylhet", "Rajshahi"}
print("Is Sylhet in  districts?", "Sylhet" in districts)
print("Is Barishal not in  districts?", "Barishal" not in districts)

# D. Essential Built in Function
runs = [45, 22, 13, 56]
print("Total innings:", len(runs))
print("Total runs:", sum(runs))
print("Lowest score:", min(runs))
print("Highest score:", max(runs))   
print("Sorted runss:", sorted(runs))

# E.Interating in lists
snacks = ["Singara", "samucha", "fuchka"]
for i in snacks:
    print("Order:", i)

    #2    
# A. Addings items
bazar = ["Rice", "lentils"]
bazar.append("Hilsha")
bazar.insert(1, "Onion")
bazar.extend(["Oil","Salt"])
print("Bazar list:", bazar)

