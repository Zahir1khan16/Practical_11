# 1. Local Scope Example
def my_function():
    x = 10  # Local variable (only exists inside this function)
    print(x)


my_function()  # Output: 10
# print(x)     # ERROR: This would fail because x is not defined outside the function

# 2. Global Scope Example
y = 20  # Global variable (accessible everywhere)


def access_global():
    print(y)  # Can access global variable


access_global()  # Output: 20


# 3. Modifying Global Scope
def modify_global():
    global y
    y = 30  # Now modifying the global variable


modify_global()
print(y)  # Output: 30