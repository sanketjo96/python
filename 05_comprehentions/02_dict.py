furniture_cost_rs = {
    "sofa set": 30,
    "bed": 400,
    "kitchen top": 700
}

furniture_cost_usd = {
    item: cost / 91
    for item, cost in furniture_cost_rs.items()
}

print(furniture_cost_usd)