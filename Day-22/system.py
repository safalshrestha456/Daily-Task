# ============================================================================
# Day 22: Employee Management System (Core Engine)
# Topic: Business Logic, Collections, Serialization & Analytical Reporting
# ============================================================================

import json
from typing import Dict, List, Optional
from models import Employee, FullTimeEmployee, PartTimeEmployee, Manager


class EmployeeManagementSystem:
    """
    Central administrative engine managing the employee directory,
    payroll calculations, departmental analytics, and JSON persistence.
    """

    def __init__(self, company_name: str = "DevFlow Enterprise"):
        self.company_name = company_name
        self._directory: Dict[str, Employee] = {}

    def add_employee(self, employee: Employee) -> bool:
        """Register a new employee in the directory."""
        if employee.emp_id in self._directory:
            raise KeyError(f"Employee with ID '{employee.emp_id}' already exists.")
        self._directory[employee.emp_id] = employee
        return True

    def get_employee(self, emp_id: str) -> Optional[Employee]:
        """Look up an employee by their unique ID."""
        return self._directory.get(emp_id)

    def list_all_employees(self) -> List[Employee]:
        """Return a sorted list of all registered employees."""
        return sorted(list(self._directory.values()))

    def filter_by_department(self, dept: str) -> List[Employee]:
        """Return all employees belonging to a specific department."""
        return [e for e in self._directory.values() if e.department.lower() == dept.lower().strip()]

    def update_base_salary(self, emp_id: str, new_salary: float) -> bool:
        """Adjust base salary for an existing employee."""
        emp = self.get_employee(emp_id)
        if not emp:
            raise KeyError(f"Employee ID '{emp_id}' not found.")
        emp.base_salary = new_salary
        return True

    def remove_employee(self, emp_id: str) -> bool:
        """Deregister an employee from the system."""
        if emp_id not in self._directory:
            raise KeyError(f"Employee ID '{emp_id}' not found.")
        del self._directory[emp_id]
        return True

    # --- Payroll Processing & Reporting ---

    def process_payroll(self) -> dict:
        """
        Execute polymorphic payroll calculations across all active personnel.
        Returns company-wide payroll ledger and aggregate expenditure.
        """
        ledger = []
        total_gross = 0.0
        total_tax = 0.0
        total_net = 0.0

        for emp in self.list_all_employees():
            pay = emp.calculate_salary()
            total_gross += pay["gross"]
            total_tax += pay["tax"]
            total_net += pay["net"]

            ledger.append({
                "id": emp.emp_id,
                "name": emp.name,
                "role": emp.get_role(),
                "department": emp.department,
                "gross": pay["gross"],
                "tax": pay["tax"],
                "net": pay["net"],
            })

        return {
            "company": self.company_name,
            "total_headcount": len(self._directory),
            "total_gross_payout": round(total_gross, 2),
            "total_tax_withheld": round(total_tax, 2),
            "total_net_payout": round(total_net, 2),
            "ledger": ledger,
        }

    def print_payroll_summary(self):
        """Format and print an executive payroll statement to stdout."""
        summary = self.process_payroll()
        print("\n" + "=" * 80)
        print(f"             {self.company_name.upper()} - MONTHLY PAYROLL STATEMENT")
        print("=" * 80)
        print(f"{'ID':<8} | {'Name':<18} | {'Department':<14} | {'Gross ($)':<10} | {'Tax ($)':<8} | {'Net ($)'}")
        print("-" * 80)

        for row in summary["ledger"]:
            print(f"{row['id']:<8} | {row['name']:<18} | {row['department']:<14} | {row['gross']:>9.2f} | {row['tax']:>8.2f} | {row['net']:>8.2f}")

        print("=" * 80)
        print(f"Total Staff: {summary['total_headcount']} | Gross: ${summary['total_gross_payout']:,.2f} | Tax: ${summary['total_tax_withheld']:,.2f} | Net: ${summary['total_net_payout']:,.2f}")
        print("=" * 80 + "\n")

    # --- Departmental Statistics ---

    def get_department_analytics(self) -> dict:
        """Calculate headcount and payroll allocation grouped by department."""
        dept_data = {}
        for emp in self._directory.values():
            d = emp.department
            if d not in dept_data:
                dept_data[d] = {"count": 0, "total_net": 0.0}
            dept_data[d]["count"] += 1
            dept_data[d]["total_net"] += emp.calculate_salary()["net"]

        return dept_data

    # --- JSON Persistence ---

    def save_to_file(self, filepath: str):
        """Export system state to a JSON file."""
        data = {
            "company_name": self.company_name,
            "employees": [e.to_dict() for e in self._directory.values()],
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"Directory successfully saved to '{filepath}'.")

    def load_from_file(self, filepath: str):
        """Reconstruct directory state from a JSON file."""
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.company_name = data.get("company_name", self.company_name)
        self._directory.clear()

        for d in data.get("employees", []):
            role = d.get("role", "")
            if "Manager" in role:
                emp = Manager(
                    d["emp_id"], d["name"], d["email"], d["department"],
                    d["base_salary"], d.get("management_bonus", 15000.0)
                )
            elif "Part-Time" in role:
                emp = PartTimeEmployee(
                    d["emp_id"], d["name"], d["email"], d["department"],
                    d.get("hourly_rate", 50.0), d.get("hours_worked", 0.0)
                )
            else:
                emp = FullTimeEmployee(
                    d["emp_id"], d["name"], d["email"], d["department"],
                    d["base_salary"], d.get("allowance", 5000.0)
                )
            self._directory[emp.emp_id] = emp

        print(f"Loaded {len(self._directory)} employees from '{filepath}'.")
