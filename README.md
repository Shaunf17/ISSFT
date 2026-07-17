# Python Programming Examples

Welcome to the course repository!

This repository contains all of the examples we have covered throughout the course. Each folder demonstrates a different programming concept that you can explore, modify, and build upon.

Remember: **The best way to learn programming is by experimenting!** Don't be afraid to break the code—you can always fix it again.

---

# Requirements

Before running these examples you should have:

- Python 3 installed
- Visual Studio Code
- The Python extension for VS Code

Some examples also require additional modules. If so, install them using:

```bash
pip install module_name
```

For example:

```bash
pip install flask
```

---

# Topics Covered

## Hello World

Your first Python program.

Topics:
- Printing to the console
- Running a Python program

Example:

```python
print("Hello, World!")
```

---

## Variables

Learn how computers store information.

Topics:
- Strings
- Integers
- Floats
- Booleans

Example:

```python
name = "Shaun"
age = 29

print(name)
print(age)
```

---

## User Input

Allow the user to interact with your program.

Topics:
- input()
- Storing user input
- Converting data types

Example:

```python
name = input("What is your name? ")

print("Hello", name)
```

---

## If Statements

Make decisions in your programs.

Topics:
- if
- elif
- else
- Comparison operators

Example:

```python
age = 18

if age >= 18:
    print("Adult")
else:
    print("Child")
```

---

## Loops

Repeat code automatically.

Topics:
- for loops
- while loops
- range()

Example:

```python
for number in range(5):
    print(number)
```

---

## Functions

Organise your code into reusable blocks.

Topics:
- Creating functions
- Parameters
- Returning values

Example:

```python
def greet(name):
    print("Hello", name)

greet("Alice")
```

---

## Lists

Store multiple pieces of data.

Topics:
- Lists
- Accessing items
- Adding items
- Removing items
- Looping through lists

Example:

```python
animals = ["Dog", "Cat", "Rabbit"]

for animal in animals:
    print(animal)
```

---

## File Handling

Read and write files.

Topics:
- Opening files
- Reading files
- Writing files

Example:

```python
with open("hello.txt", "w") as file:
    file.write("Hello World!")
```

---

## Object-Oriented Programming

Create your own data types.

Topics:
- Classes
- Objects
- Constructors
- Methods

Example:

```python
class Dog:

    def __init__(self, name):
        self.name = name

dog = Dog("Buddy")

print(dog.name)
```

---

## Modules

Reuse code written by other people.

Topics:
- import
- pip
- Using libraries

Example:

```python
import random

print(random.randint(1, 10))
```

---

## Flask Web Development

Create your own website using Python.

Topics:
- Routes
- HTML
- Templates
- CSS
- Forms

Run the Flask app with:

```bash
python app.py
```

Then open:

```
http://127.0.0.1:5000
```

---

## Git

Version control allows programmers to save their work and collaborate with others.

Useful commands:

```bash
git init
git add .
git commit -m "Initial commit"
git push
git pull
```

---

# Challenge Yourself!

Can you...

⭐ Change the colours of the website?

⭐⭐ Add another page?

⭐⭐⭐ Add another animal?

⭐⭐⭐⭐ Improve the guessing game?

⭐⭐⭐⭐⭐ Create your own Flask website?

---

# Tips

- Read error messages carefully.
- Google is a programmer's best friend.
- Make small changes and test often.
- If something breaks, don't panic!
- Programming takes practice.

---

# Remember

> Every expert programmer was once a beginner.

The goal isn't to memorise everything.

The goal is to understand how to solve problems.

Happy coding! 🚀