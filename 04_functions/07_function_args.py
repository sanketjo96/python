# Passing plain one arg
def rennovate(room): 
    print(f"Rennovating {room}")

rennovate("kitchen")


# Passing multiple args
def rennovate_rooms(*args):
    for room in args:
        print(f"Rennovating {room}")

rennovate_rooms("kitchen", "bath", "hall")


# Passing keyword args
def rennovate_rooms_with_cost(kitchen, hall, bath):
    print(f"Rennovating kitchen {kitchen}")
    print(f"Rennovating hall {hall}")
    print(f"Rennovating bath {bath}")

rennovate_rooms_with_cost(kitchen=1000, hall=2000, bath=1500)

# passing both args and keyword args
def rennovate_rooms_with_cost_and_time(*args, **kwargs):
    for room in args:
        print(f"Rennovating {room}")
    for room, cost in kwargs.items():
        print(f"Rennovating {room} with cost {cost}")
        
rennovate_rooms_with_cost_and_time("kitchen", "hall", "bath", kitchen=1000, hall=2000, bath=1500) 