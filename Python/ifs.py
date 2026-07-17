# We can use if statements to control the flow of logic throughout our program

if 2 > 1:                           # This evaluates to True
    print("2 is greater than 1")    # This print will run

# If statements always want to run the first line if whatever you're checking equates to True
# We can prove this with the following

if True:                            # We're saying this will always be true
    print("This will always run")   # Therefore this will always run

# We can use variables to control the flow of logic also

x = 5

if x > 1:
    print("x is greater than 1")

# We can also compare variables with each other
# NOTE, check your types first! Make sure you're only comparing ints/floats with other ints/floats, 
# & strings with other strings

x = 10
y = 1

if x > 1:
    print("x is greater than y")

# We can use it for inputs too (if we remember to convert the type to int!)

x = input("First letter")
y = input("Second letter")

if x > y:
    print(f"{x} is greater than {y}")
else:
    print(f"{x} is less than {y}")
    

# We can check multiple conditions at once using 'and', 'is', 'or', and 'not'

x = 10

if x > 1 and x < 15:                    # Check x is greater than 1 and less than 15
    print("x is between 1 and 15")


if x >= 10 and not x == 20:             # Check x is greater than or equal to 10 and that it is not equal to 20
    print("Something")