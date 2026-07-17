# A function is a reusable block of code
# Functions help us avoid repeating ourselves

def say_hello():
    print("Hello!")

# We call (run) a function by writing its name followed by ()

say_hello()
say_hello()

# Functions can accept information called parameters

def greet(name):
    print("Hello", name)

greet("Alice")
greet("Bob")

# Functions can return a value

def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)

print(result)

# We can use returned values immediately

print(add_numbers(10, 20))