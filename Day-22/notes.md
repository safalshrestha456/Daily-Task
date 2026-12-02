# Day 22 Study Notes: Python OOP, Architecture & Virtual Environments

## 1. Object-Oriented Programming (OOP) in Python

### The Class and Object Relationship
A **class** is a blueprint defining attributes (data) and methods (behavior). An **object** is a concrete instance of that class allocated in memory:

```python
class Developer:
    def __init__(self, name: str, stack: str):
        self.name = name          # Public instance attribute
        self.stack = stack

    def introduce(self):
        return f"Hi, I'm {self.name}, working on {self.stack}."
```

---

## 2. The Four Pillars of OOP

### A. Encapsulation & Properties
Encapsulation bundles data with the methods that operate on that data and restricts direct access to internal state.

Python uses naming conventions for visibility:
- `public_var`: Accessible anywhere.
- `_protected_var`: Internal to class and subclasses (convention).
- `__private_var`: Name-mangled by Python (`_ClassName__private_var`).

```python
class Account:
    def __init__(self, balance: float):
        self._balance = float(balance)

    @property
    def balance(self) -> float:
        """Getter property."""
        return self._balance

    @balance.setter
    def balance(self, value: float):
        """Setter with defensive validation."""
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = float(value)
```

### B. Inheritance & `super()`
Subclasses inherit attributes and methods from a parent class, enabling code reuse:

```python
class Manager(FullTimeEmployee):
    def __init__(self, emp_id, name, email, department, salary, bonus):
        # Call parent constructor
        super().__init__(emp_id, name, email, department, salary)
        self.bonus = bonus
```

### C. Polymorphism
Polymorphism allows different classes to implement methods with the same name, enabling client code to treat them interchangeably:

```python
employees: List[Employee] = [full_time, part_time, manager]

for emp in employees:
    # Each calls its own specialized calculate_salary() method
    payslip = emp.calculate_salary()
    print(f"{emp.name}: Net Payout = ${payslip['net']}")
```

### D. Abstraction with `abc.ABC`
Abstract Base Classes define common interfaces that concrete subclasses **must** implement:

```python
from abc import ABC, abstractmethod

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self) -> dict:
        pass  # Subclasses must implement this, or Python raises TypeError on instantiation
```

---

## 3. Python Special (Dunder) Methods

Special methods begin and end with double underscores (`__`):

| Method | Invocation | Purpose |
| :--- | :--- | :--- |
| **`__init__`** | `obj = MyClass()` | Constructor / Initializer |
| **`__str__`** | `str(obj)`, `print(obj)` | Readable string representation for end users |
| **`__repr__`** | `repr(obj)`, terminal output | Unambiguous representation for developers |
| **`__eq__`** | `a == b` | Custom equality logic |
| **`__lt__`** | `a < b`, `sorted(list)` | Less-than comparison for sorting |
| **`__len__`** | `len(obj)` | Returns length of collection |

---

## 4. Class Methods vs Static Methods

```python
class SystemConfig:
    version = "1.0.0"

    @classmethod
    def get_version(cls):
        """Has access to the class object via cls."""
        return cls.version

    @staticmethod
    def is_valid_id(emp_id: str) -> bool:
        """Isolated utility function; no access to cls or self."""
        return emp_id.startswith("EMP-") and len(emp_id) == 7
```

---

## 5. Python Virtual Environments (`venv`)

### Why Isolation Matters
A virtual environment is a self-contained directory tree containing a specific Python installation and a distinct set of packages. This prevents version conflicts between projects (e.g. FastAPI 0.100 vs FastAPI 0.115).

### Core Commands Cheat Sheet:
```bash
# 1. Create a virtual environment named .venv
python -m venv .venv

# 2. Activate environment
# On Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# On Linux/macOS:
source .venv/bin/activate

# 3. Install packages in isolation
pip install fastapi uvicorn strawberry-graphql sqlalchemy

# 4. Save installed dependencies to requirements file
pip freeze > requirements.txt

# 5. Reinstall dependencies in new environment
pip install -r requirements.txt

# 6. Deactivate environment
deactivate
```
