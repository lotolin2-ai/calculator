def add (x, y):
    return x + y

def subtract (x, y):
    return x - y

def multiple (x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    else:
        return x / y

print("select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiple")
print("4. Divide")

