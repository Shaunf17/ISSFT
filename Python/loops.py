# We can use loops to execute lines of code multiple times
# This can be used to reduce code redundancy and avoid repeating ourselves

# A for loop will repeat a block of code for every value in a sequence
# The range() function creates a sequence of numbers

for i in range(10):         # When the loop starts, make a new variable called i and set it to 0
    print(i)                # This will print 0, 1, 2, 3, ... 9

# We can also specify where the loop should start and stop

for i in range(1, 11):      # Start at 1 and stop before 11
    print(i)                # This will print 1, 2, 3, ... 10

# We can loop through a list of values too

animals = ["cat", "dog", "rabbit"]

for animal in animals:     # animal will be assigned each value in the list one at a time
    print(animal)          # This will print each animal name

# A while loop keeps running while a condition is True

count = 0

while count < 5:           # Keep looping while count is less than 5
    print(count)           # This will print 0, 1, 2, 3, 4
    count += 1             # Increase count by 1 each time
    
# We can use break to stop a loop early

for i in range(10):
    if i == 5:
        break
    print(i)

# We can use continue to skip the rest of the current loop iteration

for i in range(10):
    if i == 5:
        continue
    print(i)