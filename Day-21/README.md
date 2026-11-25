# Day 21: Python Revision (Variables, Collections, Control Flow & Functions)

## 🎯 Day 21 Overview & Objectives

In **Day 21**, we officially launch **Week 5: Python + FastAPI + GraphQL Backend Basics**, kicking off **Month 2: Backend Development & Full Stack Integration** of the 2-Month Internship.

Today's focus is building core programmatic fluency in **Python 3** through three practical, production-structured CLI applications:
1. **Student Result Calculator (`student_result_calculator.py`):**
   - Ingests student dictionaries containing subject marks.
   - Computes total marks, percentage, 4.0 scale GPA, letter grades (`A+` through `F`), division rankings, and class-wide statistics.
2. **Interactive Number Guessing Game (`number_guessing_game.py`):**
   - Multi-tier difficulty levels (Easy: 1–50, Medium: 1–100, Hard: 1–200).
   - Proximity algorithms generating intelligent directional hints (*"Burning Hot!"*, *"Warm"*, *"Freezing"*).
   - Score multiplier system and replay loops.
3. **Advanced Scientific Calculator (`advanced_calculator.py`):**
   - Arithmetic operations (`+`, `-`, `*`, `/`, `//`, `%`, `**`).
   - Scientific methods (Square root, Factorial, Log10, Percentages).
   - Session calculation memory with formatted history logging.
   - Robust defensive exception handling (`ZeroDivisionError`, `ValueError`).
4. **Master Suite Launcher & Self-Test Verifier (`main.py`):**
   - Central interactive CLI launcher with automated assertion verification tests.

---

## 🏗️ Project Architecture & Components

```
Day-21/
├── student_result_calculator.py       # Academic ledger, GPA & division calculator
├── number_guessing_game.py            # Randomization, proximity hints & game loop
├── advanced_calculator.py             # Math engine with memory stack & error guards
├── main.py                            # Interactive menu & automated assertion test suite
├── README.md                          # Comprehensive project documentation
└── notes.md                           # Python 3 core fundamentals & study guide
```

---

## 🚀 How to Run Locally

### Run Master Suite & Automated Self-Tests
```bash
cd Day-21
python main.py --test
```

### Run Student Result Calculator
```bash
python student_result_calculator.py
```

### Run Number Guessing Game
```bash
python number_guessing_game.py
```

### Run Advanced Calculator
```bash
python advanced_calculator.py
```

---

## 📌 Deliverables Checklist
- [x] Student Result Calculator with GPA and Division calculations ([student_result_calculator.py](./student_result_calculator.py))
- [x] Number Guessing Game with multi-level difficulties and proximity hints ([number_guessing_game.py](./number_guessing_game.py))
- [x] Scientific & Standard Calculator with memory history ([advanced_calculator.py](./advanced_calculator.py))
- [x] Master launcher and automated test verification suite ([main.py](./main.py))
- [x] Clear, educational inline comments in all source files
- [x] Comprehensive Python 3 revision study guide ([notes.md](./notes.md))
