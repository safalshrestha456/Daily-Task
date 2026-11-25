# ============================================================================
# Day 21: Student Result Calculator
# Topic: Python Revision - Variables, Lists, Dictionaries, Loops, Functions
# ============================================================================

def calculate_grade(percentage):
    """
    Calculate Letter Grade and Grade Point Average (GPA) on a 4.0 scale
    based on overall percentage.
    """
    if percentage >= 90:
        return "A+", 4.0, "Outstanding"
    elif percentage >= 80:
        return "A", 3.6, "Excellent"
    elif percentage >= 70:
        return "B+", 3.2, "Very Good"
    elif percentage >= 60:
        return "B", 2.8, "Good"
    elif percentage >= 50:
        return "C+", 2.4, "Satisfactory"
    elif percentage >= 40:
        return "C", 2.0, "Pass"
    else:
        return "F", 0.0, "Fail"


def calculate_division(percentage, is_passed):
    """
    Calculate academic division based on percentage and pass status.
    """
    if not is_passed:
        return "Failed"
    if percentage >= 80:
        return "Distinction"
    elif percentage >= 60:
        return "First Division"
    elif percentage >= 50:
        return "Second Division"
    else:
        return "Third Division"


def process_student_results(student):
    """
    Process raw subject scores for a single student dictionary.
    Computes total marks, percentage, GPA, pass/fail status, and division.
    """
    PASS_MARK = 40
    FULL_MARK_PER_SUBJECT = 100

    marks = student["marks"]
    total_obtained = sum(marks.values())
    total_possible = len(marks) * FULL_MARK_PER_SUBJECT
    percentage = (total_obtained / total_possible) * 100

    # A student passes only if every subject score is >= 40
    is_passed = all(score >= PASS_MARK for score in marks.values())

    grade, gpa, remarks = calculate_grade(percentage)
    division = calculate_division(percentage, is_passed)

    return {
        "id": student["id"],
        "name": student["name"],
        "marks": marks,
        "total": total_obtained,
        "max_marks": total_possible,
        "percentage": round(percentage, 2),
        "grade": grade if is_passed else "F",
        "gpa": gpa if is_passed else 0.0,
        "status": "PASSED" if is_passed else "FAILED",
        "division": division,
        "remarks": remarks if is_passed else "Need Re-examination",
    }


def display_results_report(students_data):
    """
    Format and display an academic grade ledger in a clean ASCII table.
    """
    print("\n" + "=" * 90)
    print("                     ACADEMIC PERFORMANCE & GRADE LEDGER")
    print("=" * 90)
    header = f"{'ID':<8} | {'Student Name':<18} | {'Total':<7} | {'%':<6} | {'GPA':<5} | {'Grade':<6} | {'Status':<7} | {'Division'}"
    print(header)
    print("-" * 90)

    for s in students_data:
        row = (
            f"{s['id']:<8} | {s['name']:<18} | "
            f"{s['total']:<3}/{s['max_marks']:<3} | "
            f"{s['percentage']:>5.1f}% | "
            f"{s['gpa']:>4.2f} | "
            f"{s['grade']:<6} | "
            f"{s['status']:<7} | "
            f"{s['division']}"
        )
        print(row)

    print("=" * 90)

    # Class performance statistics
    passed_count = sum(1 for s in students_data if s["status"] == "PASSED")
    total_count = len(students_data)
    avg_percentage = sum(s["percentage"] for s in students_data) / total_count if total_count else 0
    top_performer = max(students_data, key=lambda s: s["percentage"]) if students_data else None

    print(f"Cohort Summary: Total Students: {total_count} | Passed: {passed_count} | Failed: {total_count - passed_count}")
    print(f"Pass Rate: {(passed_count / total_count) * 100:.1f}% | Average Score: {avg_percentage:.2f}%")
    if top_performer:
        print(f"Top Scorer: {top_performer['name']} ({top_performer['percentage']}%, Grade: {top_performer['grade']})")
    print("=" * 90 + "\n")


def main():
    """
    Sample execution with demonstration dataset and optional interactive entry.
    """
    sample_students = [
        {
            "id": "STD-01",
            "name": "Safal Shrestha",
            "marks": {"Frontend": 94, "Backend": 88, "Database": 92, "DevOps": 85},
        },
        {
            "id": "STD-02",
            "name": "Aarav Sharma",
            "marks": {"Frontend": 78, "Backend": 82, "Database": 74, "DevOps": 69},
        },
        {
            "id": "STD-03",
            "name": "Pooja Thapa",
            "marks": {"Frontend": 65, "Backend": 58, "Database": 62, "DevOps": 71},
        },
        {
            "id": "STD-04",
            "name": "Bikash Gurung",
            "marks": {"Frontend": 88, "Backend": 36, "Database": 72, "DevOps": 64},  # Failed Backend
        },
        {
            "id": "STD-05",
            "name": "Smriti Adhikari",
            "marks": {"Frontend": 91, "Backend": 95, "Database": 89, "DevOps": 93},
        },
    ]

    processed = [process_student_results(s) for s in sample_students]
    display_results_report(processed)


if __name__ == "__main__":
    main()
