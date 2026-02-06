# CJR-Project
🐍 PYTHON – MODULES, CUSTOM MODULES & EXCEPTIONS
________________________________________
1️⃣ Modules in Python
🔹 What is a Module?
A module is a Python file (.py) that contains:
•	Functions
•	Variables
•	Classes
Python already provides many built-in modules.
________________________________________
🔹 Why & When to Use Modules?
•	Reuse code across projects
•	Keep code organized
•	Avoid writing everything in one file
•	Use powerful built-in functionality
________________________________________
🔹 Example 1: Using a Built-in Module (math)
import math

print(math.sqrt(16))
print(math.factorial(5))
Output:
4.0
120
🔹 When used?
•	Mathematical calculations
•	Scientific and analytics work
________________________________________
🔹 Example 2: Import specific functions
from math import sqrt, pow

print(sqrt(25))
print(pow(2, 3))
Output:
5.0
8.0
🔹 Why use this?
•	Cleaner code
•	Avoid typing math. repeatedly
________________________________________
🔹 Example 3: Rename module (alias)
import math as m

print(m.pi)
Output:
3.141592653589793
🔹 When?
•	Shorter code
•	Avoid name conflicts
________________________________________
2️⃣ Custom Modules
🔹 What is a Custom Module?
A custom module is a user-created Python file that contains reusable code.
________________________________________
🔹 Why & When to Use Custom Modules?
•	Share logic across files
•	Maintain large projects
•	Follow professional coding standards
________________________________________
🔹 Example: Create Custom Module
📁 File: calculator.py
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
________________________________________
📁 File: main.py
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 3))
Output:
15
7
________________________________________
🔹 Import only required functions
from calculator import add

print(add(7, 8))
Output:
15
________________________________________
🔹 Why not write everything in one file?
❌ Hard to maintain
❌ Hard to debug
❌ Not reusable
✅ Modules solve all these problems.
________________________________________
3️⃣ Exceptions in Python
🔹 What is an Exception?
An exception is a runtime error that stops program execution.
________________________________________
🔹 Why Handle Exceptions?
•	Prevent program crash
•	Handle unexpected inputs
•	Improve user experience
________________________________________
🔹 Example: Error without exception handling
x = 10
y = 0
print(x / y)
Output:
ZeroDivisionError: division by zero
________________________________________
4️⃣ Try–Except Block
🔹 What is try-except?
Used to catch and handle errors.
________________________________________
Example
try:
    x = 10
    y = 0
    print(x / y)
except:
    print("Cannot divide by zero")
Output:
Cannot divide by zero
________________________________________
🔹 When to Use?
•	User input
•	File handling
•	API calls
•	Data processing
________________________________________
5️⃣ Handling Specific Exceptions
try:
    num = int("abc")
except ValueError:
    print("Invalid number")
Output:
Invalid number
________________________________________
🔹 Why specific exceptions?
•	Better debugging
•	Clear error handling
________________________________________
6️⃣ Try–Except–Else
try:
    x = 10
    y = 2
    print(x / y)
except ZeroDivisionError:
    print("Error")
else:
    print("Division successful")
Output:
5.0
Division successful
________________________________________
7️⃣ Finally Block
🔹 What is finally?
Always executes — error or no error.
try:
    print(10 / 2)
except:
    print("Error")
finally:
    print("Execution completed")
Output:
5.0
Execution completed
________________________________________
🔹 Use case
•	Closing files
•	Releasing resources
•	Database connections
________________________________________
8️⃣ Raise Custom Exceptions
🔹 Why raise exceptions?
•	Validate business rules
•	Control program flow
________________________________________
Example
age = -5

if age < 0:
    raise ValueError("Age cannot be negative")
Output:
ValueError: Age cannot be negative
________________________________________
9️⃣ Real Data Analytics Example (Exceptions)
sales = ["100", "200", "abc", "300"]

total = 0
for s in sales:
    try:
        total += int(s)
    except ValueError:
        print("Invalid sales value:", s)

print("Total Sales:", total)
Output:
Invalid sales value: abc
Total Sales: 600
🔹 Why important?
•	Real datasets often contain bad values
•	Prevent report failures
________________________________________
📌 INTERVIEW QUESTIONS (IMPORTANT)
Q1️⃣ Difference between Module and Package?
•	Module → single .py file
•	Package → collection of modules
________________________________________
Q2️⃣ Why use Custom Modules?
•	Code reuse
•	Clean project structure
________________________________________
Q3️⃣ Difference between except and finally?
•	except → runs on error
•	finally → always runs
________________________________________
Q4️⃣ What happens if exception is not handled?
•	Program crashes
________________________________________
🎯 SUMMARY TABLE
Topic	Purpose
Module	Reuse built-in functionality
Custom Module	Reuse your own code
Exception	Handle runtime errors
try-except	Prevent crash
finally	Cleanup code

