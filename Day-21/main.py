# ============================================================================
# Day 21 Master Suite Runner
# Purpose: Interactive launcher & automated verification for Day 21 tasks:
#          1. Student Result Calculator
#          2. Number Guessing Game
#          3. Advanced Calculator
# ============================================================================

import sys
from student_result_calculator import process_student_results, display_results_report
from number_guessing_game import play_game_round
from advanced_calculator import AdvancedCalculator


def run_self_tests():
    """
    Run automated assertion tests across all 3 modules to verify logic.
    """
    print("\n[TEST] Running automated test suite for Day 21...")

    # Test 1: Student Result Calculator
    test_student = {
        "id": "T-01",
        "name": "Test Student",
        "marks": {"Sub1": 80, "Sub2": 80, "Sub3": 80, "Sub4": 80},
    }
    res = process_student_results(test_student)
    assert res["total"] == 320, f"Expected total 320, got {res['total']}"
    assert res["percentage"] == 80.0, f"Expected 80.0%, got {res['percentage']}"
    assert res["status"] == "PASSED", "Student should pass"
    assert res["division"] == "Distinction", "80% should be Distinction"
    print("  ✓ student_result_calculator passed assertions.")

    # Test 2: Calculator
    calc = AdvancedCalculator()
    assert calc.add(10, 5) == 15
    assert calc.subtract(20, 8) == 12
    assert calc.multiply(6, 7) == 42
    assert calc.divide(100, 4) == 25.0
    assert calc.power(2, 5) == 32
    assert calc.square_root(81) == 9.0
    assert calc.factorial(5) == 120
    print("  ✓ advanced_calculator passed assertions.")

    # Test 3: Number Guessing Game simulated run
    from number_guessing_game import provide_proximity_hint
    assert "EXACT MATCH" in provide_proximity_hint(50, 50)
    assert "BURNING HOT" in provide_proximity_hint(48, 50)
    assert "WARM" in provide_proximity_hint(42, 50)
    assert "FREEZING" in provide_proximity_hint(10, 50)
    print("  ✓ number_guessing_game passed proximity assertion checks.")

    print("[SUCCESS] All Day 21 automated self-tests passed cleanly!\n")


def main():
    while True:
        print("\n" + "=" * 55)
        print("    DAY 21: PYTHON REVISION ASSIGNMENT MASTER SUITE")
        print("=" * 55)
        print(" 1. Run Student Result Calculator (Academic Ledger)")
        print(" 2. Run Number Guessing Game")
        print(" 3. Run Advanced Scientific Calculator")
        print(" 4. Run Automated Test Verification")
        print(" 5. Exit")
        print("=" * 55)

        choice = input("Select an option (1-5) [default: 4]: ").strip() or "4"

        if choice == "1":
            from student_result_calculator import main as run_students
            run_students()
        elif choice == "2":
            from number_guessing_game import main as run_game
            run_game()
        elif choice == "3":
            from advanced_calculator import run_interactive_calculator
            run_interactive_calculator()
        elif choice == "4":
            run_self_tests()
        elif choice == "5":
            print("Exiting Day 21 Master Suite. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-5.")


if __name__ == "__main__":
    # If run in automated environment, run self tests by default
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_self_tests()
    else:
        run_self_tests()
