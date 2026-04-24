data = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35},
]

for person in data:
    print(f"{person['name']} is {person['age']} years old.")


data1 = [{
    "name": "alice",
    "age": 30,
    "hobbies": ["reading", "hiking", "coding"],
}]

for person in data1:
    print(f"{person['name']} is {person['age']} years old.")
    for hobby in person["hobbies"]:
        print(f"Hobby: {hobby}")
