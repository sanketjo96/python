rooms = ["kitchen", "living room", "bedroom", "bathroom"]

selected_rooms = [i for i in rooms if "room" in i]
print(selected_rooms)


furniture_price = [100, 2000, 700, -300]

selected_price = [i for i in furniture_price if i > 500]
print(selected_price)