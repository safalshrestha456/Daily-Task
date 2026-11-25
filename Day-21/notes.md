# Day 21 Study Notes: Python 3 Fundamentals & Core Revision

## 1. Python Primitive Data Types

Python is dynamically typed and strongly typed. Variables hold references to objects:

| Type | Syntax Example | Mutability | Common Use Case |
| :--- | :--- | :--- | :--- |
| **`int`** | `count = 42` | Immutable | Counters, IDs, discrete values |
| **`float`** | `price = 19.99` | Immutable | Percentages, measurements, currency |
| **`str`** | `name = "Safal"` | Immutable | Text messages, identifiers, tokens |
| **`bool`** | `is_active = True` | Immutable | Flags, conditional evaluation |
| **`NoneType`** | `result = None` | Immutable | Absence of value / null placeholder |

---

## 2. Python Core Collections

### A. Lists (`list`)
- Ordered, mutable sequences allowing duplicate elements.
```python
tasks = ["Setup Vite", "Write RTL Tests", "Build Backend"]
tasks.append("Deploy Docker")
print(tasks[1:3])  # Slicing: ['Write RTL Tests', 'Build Backend']
```

### B. Dictionaries (`dict`)
- Key-value hash maps with $O(1)$ average lookup complexity.
```python
student = {
    "name": "Safal Shrestha",
    "role": "Full Stack Intern",
    "gpa": 3.95
}
# Safe retrieval with default fallback:
email = student.get("email", "not_provided@domain.com")
```

### C. List & Dictionary Comprehensions
Fast, idiomatic syntax for transforming data:
```python
# Square only even numbers
evens_squared = [x ** 2 for x in range(10) if x % 2 == 0]

# Dict comprehension
grades = {"Math": 90, "Science": 85}
grade_status = {sub: ("Pass" if score >= 40 else "Fail") for sub, score in grades.items()}
```

---

## 3. Control Flow & Loops

### Loops: `for` and `while`
```python
# Iterating with index using enumerate()
for idx, student in enumerate(cohort, start=1):
    print(f"{idx}. {student['name']}")

# Looping with while condition
attempts = 5
while attempts > 0:
    attempts -= 1
```

---

## 4. Functions & Argument Types

### Default Arguments & Return Values
```python
def calculate_tax(amount: float, rate: float = 0.13) -> float:
    """Calculate tax with default 13% rate."""
    return round(amount * rate, 2)
```

### `*args` and `**kwargs`
- `*args` captures arbitrary positional arguments as a tuple.
- `**kwargs` captures arbitrary keyword arguments as a dictionary.

```python
def log_event(event_name, *tags, **metadata):
    print(f"Event: {event_name}, Tags: {tags}, Meta: {metadata}")
```

---

## 5. Defensive Exception Handling

```python
try:
    quotient = numerator / denominator
except ZeroDivisionError as e:
    print(f"Mathematical Error: {e}")
    quotient = 0.0
except TypeError:
    print("Invalid operands provided!")
else:
    print("Division succeeded without exceptions.")
finally:
    print("Execution completed.")
```

---

## 6. Python PEP 8 Best Practices
- [x] Use 4 spaces for indentation (never tabs).
- [x] Use `snake_case` for functions and variables.
- [x] Use `PascalCase` for classes.
- [x] Use `UPPER_SNAKE_CASE` for constants.
- [x] Include descriptive docstrings (`"""..."""`) for functions and modules.
