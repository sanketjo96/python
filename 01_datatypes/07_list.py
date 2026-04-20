# add, remove, extend, pop, clear, index, count, sort, reverse

chai_types = ["ginger_chai", "masala_chai", "lemon_chai"]
print(f"order for {chai_types[0]}")

chai_types[0] = "cardamom_chai"
print(f"order for {chai_types[0]}")

chai_types.append("cardamom_chai_1")
print(f"order for {chai_types[3]}")

chai_types.insert(1, "saffron_chai")
print(f"order for {chai_types[1]}")

chai_types.remove("lemon_chai")
print(f"order for {chai_types}")

europian_chai = ["english_chai", "irish_chai"]
chai_types.extend(europian_chai)
print(f"order for {chai_types}")

chai_types.pop()
print(f"order for {chai_types}")

chai_types.reverse()
print(f"order for {chai_types}")

chai_types.sort()
print(f"order for {chai_types}")

chai_types.clear()
print(f"order for {chai_types}")

# operator overloading
chai_types = ["ginger_chai", "masala_chai", "lemon_chai"]
chai_types_2 = ["cardamom_chai", "saffron_chai"]
all_chai = chai_types + chai_types_2
print(f"order for {all_chai}")

chai_types = chai_types * 2
print(f"order for {chai_types}")