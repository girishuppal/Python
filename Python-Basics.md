# Python Basics


Preferred technique is to install Python install manager

Latest version - Python 3 (Dec 2026)

Get list of all Python version installed
py list --online
Installs specific Python version
py install <versionnumber> 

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
