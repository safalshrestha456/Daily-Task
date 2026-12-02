# Day 22: Python Object-Oriented Programming & Virtual Environments

## 🎯 Day 22 Overview & Objectives

In **Day 22**, we advance through **Week 5: Python + FastAPI + GraphQL Backend Basics** by mastering **Object-Oriented Programming (OOP)** in Python and isolation via **Virtual Environments (`venv`)**:

1. **The Four Pillars of Object-Oriented Programming:**
   - **Encapsulation:** Protected instance variables (`_emp_id`, `_base_salary`) accessed via Pythonic getters and validation setters using `@property` and `@attribute.setter`.
   - **Inheritance:** Extensible class hierarchies where specialized subclasses (`FullTimeEmployee`, `PartTimeEmployee`, `Manager`) inherit common behavior from the abstract base class `Employee`.
   - **Polymorphism:** Unified interface methods such as `calculate_salary()` and `get_role()` executing distinct logic depending on the runtime concrete class.
   - **Abstraction:** Enforcing contracts using the Abstract Base Class module (`abc.ABC`, `@abstractmethod`).
2. **Magic & Dunder Methods:**
   - `__str__` for human-friendly representations.
   - `__repr__` for unambiguous developer debugging.
   - `__eq__` for identifier equality comparisons.
   - `__lt__` for native sorting via `sorted()`.
3. **Enterprise Engine (`EmployeeManagementSystem`):**
   - Full CRUD management over personnel records.
   - Company-wide payroll processing (Gross payout, statutory deductions, tax withholdings, and Net compensation).
   - Departmental headcount and expenditure analytics.
   - Persistence round-trip using JSON serialization (`save_to_file()`, `load_from_file()`).
4. **Python Virtual Environments (`venv`):**
   - Creating isolated project dependencies to avoid global package pollution before starting FastAPI in Day 23.

---

## 🏗️ Project Architecture & Components

```
Day-22/
├── models.py                          # Abstract base class & polymorphic subclasses
├── system.py                          # Administrative engine, payroll & JSON persistence
├── main.py                            # Interactive launcher & automated verification suite
├── README.md                          # Comprehensive project documentation
└── notes.md                           # Python OOP & virtual environments study guide
```

---

## 🚀 How to Run Locally

### Setup Python Virtual Environment (Recommended Practice)
```bash
# 1. Create a virtual environment named .venv
python -m venv .venv

# 2. Activate on Windows PowerShell
.\.venv\Scripts\Activate.ps1

# (Or on Linux/macOS: source .venv/bin/activate)
```

### Run Automated Tests
```bash
cd Day-22
python main.py --test
```

### Run Demonstration Payroll Report
```bash
python main.py
```

---

## 📌 Deliverables Checklist
- [x] Abstract base class `Employee` with encapsulation properties ([models.py](./models.py))
- [x] Subclasses: `FullTimeEmployee`, `PartTimeEmployee`, and `Manager`
- [x] Polymorphic `calculate_salary()` and `get_role()` implementations
- [x] `EmployeeManagementSystem` administrative engine ([system.py](./system.py))
- [x] Monthly payroll aggregation and tax deduction ledger
- [x] JSON export and restore persistence methods
- [x] Master runner with automated assertion verification ([main.py](./main.py))
- [x] Comprehensive OOP and `venv` guide ([notes.md](./notes.md))
