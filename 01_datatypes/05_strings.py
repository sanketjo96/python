# strings - imutable

chai_type = "ginger_chi"
customer_name = "Priya"
print(f"order for {customer_name} as {chai_type}")

print(f"order for {customer_name[0]}")
print(f"order for {customer_name[1]}")
print(f"order for {customer_name[4]}")

print(f"order {chai_type[0:6]}") # 6 is exclusive
print(f"order {chai_type[7:]}") # from 7 to end


print(f"order {chai_type[0:7:1]}") # 1 is for step, default is 1
print(f"order {chai_type[0:7:2]}") # 2

print(f"order {chai_type[::-1]}") # reverse the string