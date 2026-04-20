interior_ratio = (2,1,2)
print(f"Interior Ratio {interior_ratio}")

interior_ratio[0] = 3 # error, tuple is immutable

civil_quotes, wood_work, electronics = interior_ratio
print(f"Civil Quotes {civil_quotes}")
print(f"Wood Work {wood_work}")
print(f"Electronics {electronics}")