def manageOrders():
    counter = 10;
    return lambda x: x * counter 
order = manageOrders()
print(order(2)) # 20