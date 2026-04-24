
# Simple printing using range of numbers
# end of range is not inclusive
for token in range(1,10):
    print(f"Serving token for {token}")

# printing list
rooms = ['hall', 'kitchen', 'bderoom1', 'bedroom2']
for room in rooms:
    print(f"printing room {room}")

# How to print list with room number ?
# enumarate returns tuple from lists
for (index, room)  in enumerate(rooms, 1):
    print(f"printing room {index} {room}")


# Printing list data in sync
roomIds = [202, 704, 501, 200]
for (index, room) in enumerate(rooms):
    print(f"Printing list item in sync {room} {roomIds[index]}")

# zip function to print list data in sync
for name, roomid in zip(rooms, roomIds):
    print(f"Printing in sync {room} {roomid}")