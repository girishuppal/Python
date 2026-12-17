
# Basic Print
print('Hello World !')

x = 1
y = 2
print(x + y)


# Read File content
from pathlib import Path
print(Path("test.txt").read_text())


# Use Math library
import math
math.sqrt(144)


# Get input from user
full_name = input('What is your name: ')
age = input('How old are you? ')

print(full_name)
print(age)
