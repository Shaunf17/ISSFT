# We can make new variables simply by picking a name, and assigning a value

x = 1   # Declare variable x and assign it a value of 1

# Variables can hold different types of data

my_string = "This is a string"  # String - Anything between " " is considered a string. Think of this as plain text
my_integer = 100                # Integer - Any whole number
my_float = 3.5                  # Float - A decimal number
my_bool = True                  # Boolean - Can only ever be True or False (remember the capital at the start!)
my_none = None                  # None - An empty variable, absolutely nothing here, not even 0


# We can combine variables together and perform mathematical operations

num1 = 5
num2 = 10

num3 = num1 + num2      # We are declaring a new variable num3 and assigning it whatever the value of num1 + num2 is

print(num3)             # This will print out 15



# Arithmetic works as expected on ints and floats, but with strings it works slightly differently

# If we try to add two strings together, they instead join into one big string

str1 = "This is the first sentence. "
str2 = "This is the second sentence"

str3 = str1 + str2      # We join the strings together

print(str3)             # This will print out "This is the first sentence. This is the second sentence"



# We can change the types of variables within the code to better suit our needs

# To check the type of a variable use type(), eg.

x = 10
print(type(x))          # This will print out 'int' or <class 'int'>


# Let's change a string into a integer

my_str = "10"              # This is still a string, even though we have a number here
my_int = int(my_str)       # Convert our string to an int

print(type(my_str))        # <class, 'str'>
print(type(my_int))        # <class, 'int'>


# If we try to convert something that's not possible, our code will break and we'll get an error

not_valid = "I want to convert this to int"
my_int = int(not_valid)    # Python won't know what to do with this string

# We will get ValueError: invalid literal for int() with base 10: 'I want to convert this to int'
