furniture_cost_rs = {
    "sofa set": 30,
    "bed": 400,
    "kitchen top": 700
}


totalCost_in_usd = sum(
    cost / 91
    for item, cost in furniture_cost_rs.items()
)

print(totalCost_in_usd)