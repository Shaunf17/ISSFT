# A list is a collection of values
# Lists are ordered and can store different data types

fruits = ["apple", "banana", "orange"]

print(fruits)          # Print the whole list
print(fruits[0])       # Print the first item
print(fruits[1])       # Print the second item

# We can add new items to a list

fruits.append("grape")
print(fruits)

# We can change an existing value

fruits[0] = "pear"
print(fruits)

# We can remove an item

fruits.remove("banana")
print(fruits)

# We can find the length of a list

print(len(fruits))