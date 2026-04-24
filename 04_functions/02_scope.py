# understanding the function scope

# local scope
def my_function():
    x = 10  # x is a local variable
    print(f"Inside the function, x = {x}")

my_function()
# print(x)  # This will raise an error because x is not defined outside the function

# global scope
y = 20  # y is a global variable    
def another_function():
    print(f"Inside the function, y = {y}")  # Accessing the global variable
    
another_function()
print(f"Outside the function, y = {y}")  # Accessing the global variable



# closure and nested functions
def outer_function():
    z = 30  # z is a variable in the outer function
    
    def inner_function():
        nonlocal z  # Declare z as nonlocal to modify it in the inner function
        z += 1
        return z  # Accessing and modifying the variable from the outer function

    return inner_function
    
inner = outer_function()

print(inner())
print(inner())