furniture = ["sofa set", "double bed", "chair", "double bed", "desk"]

unique_furniture = {item for item in furniture}
print(unique_furniture)

furniture_map = {
    "hall": ["sofa set", "tv", "cubbord", "chair"],
    "bedroom": ["double bed", "study table"],
    "kitchen": ["chair", "top"]
}

unique_items = {item for furniture in furniture_map.values() for item in furniture}
print(unique_items)