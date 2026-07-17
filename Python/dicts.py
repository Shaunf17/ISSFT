# A dictionary stores information as key-value pairs
# Think of it like a real dictionary where a word (key) has a definition (value)

student = {
    "name": "Alice",
    "age": 16,
    "course": "Computing"
}

# We can access values using their keys

print(student["name"])
print(student["age"])

# We can add new information

student["grade"] = "A"
print(student)

# We can change existing values

student["age"] = 17
print(student)

# We can loop through all of the keys and values

for key, value in student.items():
    print(key, ":", value)