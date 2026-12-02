# ============================================================================
# Day 22: Object-Oriented Employee Data Models
# Topic: Python OOP - Classes, Inheritance, Polymorphism, Abstraction & Dunder Methods
# ============================================================================

from abc import ABC, abstractmethod
from datetime import datetime


class Employee(ABC):
    """
    Abstract Base Class representing an employee entity.
    Enforces abstraction, encapsulation with getters/setters, and polymorphism.
    """

    def __init__(self, emp_id: str, name: str, email: str, department: str, base_salary: float):
        self._emp_id = emp_id          # Protected attribute
        self._name = name              # Protected attribute
        self._email = email            # Protected attribute
        self._department = department  # Protected attribute
        self._base_salary = float(base_salary)
        self.created_at = datetime.now().strftime("%Y-%m-%d")

    # --- Encapsulation: Properties & Setters ---

    @property
    def emp_id(self) -> str:
        """Read-only employee identifier."""
        return self._emp_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, new_name: str):
        if not new_name.strip():
            raise ValueError("Employee name cannot be empty.")
        self._name = new_name.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, new_email: str):
        if "@" not in new_email:
            raise ValueError("Invalid email address format.")
        self._email = new_email.strip()

    @property
    def department(self) -> str:
        return self._department

    @department.setter
    def department(self, dept: str):
        self._department = dept.strip()

    @property
    def base_salary(self) -> float:
        return self._base_salary

    @base_salary.setter
    def base_salary(self, amount: float):
        if amount < 0:
            raise ValueError("Salary cannot be negative.")
        self._base_salary = float(amount)

    # --- Polymorphic Abstract Method ---

    @abstractmethod
    def calculate_salary(self) -> dict:
        """
        Abstract method implemented by subclasses to calculate net compensation.
        Returns a dictionary containing {gross, tax, net, deductions, allowances}.
        """
        pass

    @abstractmethod
    def get_role(self) -> str:
        """Returns string representation of the employee role."""
        pass

    # --- Magic / Dunder Methods ---

    def __str__(self) -> str:
        """User-friendly string representation."""
        return f"[{self.emp_id}] {self.name} | Role: {self.get_role()} | Dept: {self.department}"

    def __repr__(self) -> str:
        """Developer debugging representation."""
        return f"<{self.__class__.__name__}(id='{self.emp_id}', name='{self.name}', dept='{self.department}')>"

    def __eq__(self, other) -> bool:
        """Equality based on unique employee identifier."""
        if isinstance(other, Employee):
            return self.emp_id == other.emp_id
        return False

    def __lt__(self, other) -> bool:
        """Sort employees alphabetically by ID."""
        if isinstance(other, Employee):
            return self.emp_id < other.emp_id
        return NotImplemented

    def to_dict(self) -> dict:
        """Serialize object to dictionary format for JSON export."""
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "base_salary": self.base_salary,
            "role": self.get_role(),
            "created_at": self.created_at,
        }


# ============================================================================
# Subclass 1: Full-Time Employee (Inheritance + Polymorphism)
# ============================================================================

class FullTimeEmployee(Employee):
    """
    Full-time salaried staff with standard health benefits, provident fund,
    and progressive income tax deduction.
    """

    def __init__(self, emp_id: str, name: str, email: str, department: str, base_salary: float, allowance: float = 5000.0):
        super().__init__(emp_id, name, email, department, base_salary)
        self.allowance = float(allowance)

    def get_role(self) -> str:
        return "Full-Time Staff"

    def calculate_salary(self) -> dict:
        gross = self.base_salary + self.allowance
        provident_fund = self.base_salary * 0.10  # 10% retirement savings
        taxable = gross - provident_fund
        income_tax = taxable * 0.12               # 12% standard income tax
        net = gross - (provident_fund + income_tax)

        return {
            "gross": round(gross, 2),
            "allowance": round(self.allowance, 2),
            "provident_fund": round(provident_fund, 2),
            "tax": round(income_tax, 2),
            "net": round(net, 2),
        }

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["allowance"] = self.allowance
        return d


# ============================================================================
# Subclass 2: Part-Time Hourly Employee (Inheritance + Polymorphism)
# ============================================================================

class PartTimeEmployee(Employee):
    """
    Part-time employee compensated based on hourly rate and logged hours.
    """

    def __init__(self, emp_id: str, name: str, email: str, department: str, hourly_rate: float, hours_worked: float = 0.0):
        # Base salary represents standard weekly baseline
        super().__init__(emp_id, name, email, department, base_salary=hourly_rate * 40)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def get_role(self) -> str:
        return "Part-Time Contractor"

    def log_hours(self, hours: float):
        """Record additional billable hours."""
        if hours < 0:
            raise ValueError("Logged hours cannot be negative.")
        self.hours_worked += float(hours)

    def calculate_salary(self) -> dict:
        gross = self.hourly_rate * self.hours_worked
        withholding_tax = gross * 0.08  # 8% contractor flat withholding tax
        net = gross - withholding_tax

        return {
            "gross": round(gross, 2),
            "hourly_rate": round(self.hourly_rate, 2),
            "hours_worked": round(self.hours_worked, 2),
            "tax": round(withholding_tax, 2),
            "net": round(net, 2),
        }

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["hourly_rate"] = self.hourly_rate
        d["hours_worked"] = self.hours_worked
        return d


# ============================================================================
# Subclass 3: Manager (Inheritance + Team Delegation)
# ============================================================================

class Manager(FullTimeEmployee):
    """
    Managerial role extending FullTimeEmployee with team leadership bonuses
    and direct reports management.
    """

    def __init__(self, emp_id: str, name: str, email: str, department: str, base_salary: float, management_bonus: float = 15000.0):
        super().__init__(emp_id, name, email, department, base_salary, allowance=10000.0)
        self.management_bonus = float(management_bonus)
        self.team_members = []

    def get_role(self) -> str:
        return "Team Manager"

    def assign_report(self, employee: Employee):
        """Add an employee to this manager's team."""
        if employee not in self.team_members:
            self.team_members.append(employee)

    def remove_report(self, employee_id: str):
        """Remove a report by ID."""
        self.team_members = [e for e in self.team_members if e.emp_id != employee_id]

    def calculate_salary(self) -> dict:
        # Base full-time calculation + leadership bonus
        base_calc = super().calculate_salary()
        gross = base_calc["gross"] + self.management_bonus
        tax = base_calc["tax"] + (self.management_bonus * 0.15)
        net = gross - (base_calc["provident_fund"] + tax)

        return {
            "gross": round(gross, 2),
            "management_bonus": round(self.management_bonus, 2),
            "allowance": base_calc["allowance"],
            "provident_fund": base_calc["provident_fund"],
            "tax": round(tax, 2),
            "net": round(net, 2),
            "team_size": len(self.team_members),
        }

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["management_bonus"] = self.management_bonus
        d["team_members_ids"] = [e.emp_id for e in self.team_members]
        return d
