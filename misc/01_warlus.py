value = 13
remender = value % 5

if remender:
    print(f"Remender is {remender}")


# use walrus operator

if (remender := value % 5):
    print(f"Remnder is {remender}")    