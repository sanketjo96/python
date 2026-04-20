# Union, intersection, difference, symmetric_difference

living_furniture = {"sofa", "table", "chair"}
kitchen_furniture = {"table", "chair", "stool"}

# Union
all_furniture = living_furniture | kitchen_furniture
print(all_furniture)

# Intersection
common_furniture = living_furniture & kitchen_furniture
print(common_furniture)

# Difference
unique_living = living_furniture - kitchen_furniture
print(unique_living)

# Symmetric Difference
exclusive_furniture = living_furniture ^ kitchen_furniture
print(exclusive_furniture)
