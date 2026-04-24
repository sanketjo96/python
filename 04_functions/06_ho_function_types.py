# Higher order functions in python


# Example Type 1: A function that takes another function as an argument
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def operate(func, x, y):
    return func(x, y)

# Example usage
result1 = operate(add, 5, 3)  # This will return 8
result2 = operate(subtract, 5, 3)  # This will return 2

print("Result of addition:", result1)
print("Result of subtraction:", result2)

# Example Type 2: A function that returns another function
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

# Example usage
double = make_multiplier(2)
triple = make_multiplier(3)

print("Double of 5:", double(5))  # This will return 10
print("Triple of 5:", triple(5))  # This will return 15

