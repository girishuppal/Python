# Python 

Virtual environment is basically a separate isolated folder for each project that holds its own packages
Built in tool in Python venv

__pycache__ folder
Stores cached bytecode in .pyc extension for imported modules

PIP is a package manager for Python

PyPy
Runs faster for certain workloads

CPython
Default most common implementation

### Introduction

- Python language is interpreted
- Python virtual machine inside the interpreter executes your Python code

### Libraries
Python has a set of standard libraries
- pathlib `files`
- os `folders`
- json
- urllib.request `http request`
- datetime `dates`
- math
- re `regular expression`
- sqllite3 `databases`


❓Dunder methods

__init__
__str__
__add__


Preferred technique is to install Python install manager

Latest version - Python 3 (Dec 2026)


Number of version you installed
py list 

py uninstall <versionnumber>

Download Python from here [Python](https://www.python.org/downloads/)
Install Code Runner extension in VS Code to run Python code

Python file extension
`.py`

> Get Python version number <br>
`python --version`

> Print Output on console <br>
`print("Hello Girish")`

> Print function ends with new line. You can override that
```
print("Hello Girish", end=" ")
print("Copenhagen")

```

> Accept Input
` str = input("Request Input: ")`

> Python Comment <br>
`# This is Python comment`

> Python Multiline String Comment <br>
```
"""
Multi line comments
goes here on and on
next line too
"""
``` 

> Run Python code <br>
`python` 
`py`

> Exit command line interface <br>
`exit()`

```
import sys
print(sys.version)
```

Python Indentation
```
if 1<2:
  print("One less than 2")
```


### Install Python

### Data Types
---

- Text str
- Number int
- Float float
- Boolean
- Tuple ( )
- List  [ ]
- Set { } unique
- Dictionary { 'Bom': 1, 'Mary':2 }


number: int =5
decimal: float = 1.6
text: str = 'Hey Girish'
isActive: bool = True

names: list = ['Bob',Tom','Chloe']
coordinates: tuple = (34.5, 45.6)
unique: set = {3,6,8,9}
data: dict = { 'name': 'Girish', 'age': 34 }

from datetime import datetime

print(datetime.now())


### Type casting
---

x = '10'
print(7 + int(x))

### F-string
---

print(f'Number: {x} ')


### Functions
```
def(add(a:int, b:int) -> int:
  return a+b

  print(add(a:1, b:2))
```

```
def greet(name: str, greeting: str = 'Hello') -> None:
  print(f'{greeting} ,{name}')


greet(name: 'Girish', greeting: 'Hola')
greet('Girish)
```

```
def func() -> None:
  print('Hey')
```
