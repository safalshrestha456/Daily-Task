# ============================================================================
# Day 22 Master Suite Runner & CLI Demo
# Purpose: Interactive launcher & automated verification for Day 22 OOP task:
#          Class-Based Employee Management System
# ============================================================================

import sys
import os
from models import FullTimeEmployee, PartTimeEmployee, Manager
from system import EmployeeManagementSystem


def populate_demo_system() -> EmployeeManagementSystem:
    """Instantiate a preconfigured corporate roster for demonstration."""
    ems = EmployeeManagementSystem(company_name="CyberDyne Engineering")

    # 1. Engineering Manager
    mgr = Manager("EMP-101", "Sarah Connor", "sarah.connor@cyberdyne.io", "Engineering", 120000.0, 20000.0)
    ems.add_employee(mgr)

    # 2. Full-Time Software Engineers
    dev1 = FullTimeEmployee("EMP-102", "Safal Shrestha", "safal.dev@cyberdyne.io", "Engineering", 85000.0, 7500.0)
    dev2 = FullTimeEmployee("EMP-103", "Alex Rivera", "alex.rivera@cyberdyne.io", "Engineering", 92000.0, 8000.0)
    ems.add_employee(dev1)
    ems.add_employee(dev2)
    mgr.assign_report(dev1)
    mgr.assign_report(dev2)

    # 3. Part-Time Technical Writer / Contractor
    writer = PartTimeEmployee("EMP-104", "Maya Lin", "maya.lin@cyberdyne.io", "Content", hourly_rate=65.0, hours_worked=80.0)
    ems.add_employee(writer)

    # 4. Product Designer
    designer = FullTimeEmployee("EMP-105", "David Chen", "david.chen@cyberdyne.io", "Design", 78000.0, 6000.0)
    ems.add_employee(designer)

    return ems


def run_automated_tests():
    """Execute unit verification assertions across models and system engine."""
    print("\n[TEST] Executing Day 22 OOP Verification Suite...")

    ems = populate_demo_system()

    # Test 1: Directory Count
    assert len(ems.list_all_employees()) == 5, "Expected 5 employees"
    print("  ✓ Employee instantiation and directory registration passed.")

    # Test 2: Encapsulation & Properties
    dev = ems.get_employee("EMP-102")
    assert dev.name == "Safal Shrestha"
    assert dev.emp_id == "EMP-102"
    dev.base_salary = 90000.0
    assert dev.base_salary == 90000.0
    print("  ✓ Encapsulation, getters, and property setters passed.")

    # Test 3: Polymorphism in calculate_salary()
    mgr = ems.get_employee("EMP-101")
    mgr_pay = mgr.calculate_salary()
    assert mgr_pay["gross"] > mgr.base_salary, "Manager gross must include allowance and management bonus"
    assert "management_bonus" in mgr_pay

    contractor = ems.get_employee("EMP-104")
    contractor_pay = contractor.calculate_salary()
    assert contractor_pay["gross"] == 65.0 * 80.0, f"Expected {65.0*80.0}, got {contractor_pay['gross']}"
    print("  ✓ Polymorphic calculate_salary() verified across distinct classes.")

    # Test 4: Payroll Aggregation
    summary = ems.process_payroll()
    assert summary["total_headcount"] == 5
    assert summary["total_gross_payout"] > 0
    assert summary["total_net_payout"] < summary["total_gross_payout"]
    print("  ✓ Payroll aggregation and tax ledger calculations passed.")

    # Test 5: JSON Persistence Cycle
    tmp_path = "test_ems_dump.json"
    try:
        ems.save_to_file(tmp_path)
        new_ems = EmployeeManagementSystem()
        new_ems.load_from_file(tmp_path)
        assert len(new_ems.list_all_employees()) == 5
        print("  ✓ JSON file export and reconstruction verified.")
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    print("[SUCCESS] All Day 22 OOP assertion tests passed cleanly!\n")


def main():
    ems = populate_demo_system()

    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_automated_tests()
        return

    # Print demonstration payroll
    run_automated_tests()
    ems.print_payroll_summary()


if __name__ == "__main__":
    main()
