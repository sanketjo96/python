# This is to demonstrate how to create simple dictionary in Python
# Create a dictionary with some key-value pairs
# How dictionary can be printed - keys, values and items
# How to add new key-value pair to the dictionary
# How to remove key-value pair from the dictionary
# How to update the value of a key in the dictionary
# How to check if a key exists in the dictionary
# How to safely access a value in the dictionary using get() method

home_furniture = {
    "living_room": "20k",
    "kitchen": "15k",
    "bedroom": "25k"
}

# Print the entire dictionary
print(home_furniture)

# Print only the keys
print(home_furniture.keys())

# Print only the values
print(home_furniture.values())

# Print key-value pairs. Note itemns are actually tuples
print(home_furniture.items())

# Add new key-value pair to the dictionary
home_furniture["dining_room"] = "18k"
print(home_furniture)

# Remove key-value pair from the dictionary
del home_furniture["kitchen"]
print(home_furniture)

# Update the value of a key in the dictionary
home_furniture["living_room"] = "22k"
print(home_furniture)

# Check if a key exists in the dictionary
print("bedroom" in home_furniture)  # True
print("kitchen" in home_furniture)  # False

# Safely access a value in the dictionary using get() method
print(home_furniture.get("living_room"))  # 22k
print(home_furniture.get("kitchen", "Not Found"))  # Not Found