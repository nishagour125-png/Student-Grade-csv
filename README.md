# Student Grade Calculator

#### Video Demo: https://youtu.be/U7pp3RH6WBs

#### Description:

**Student Grade Calculator** is a simple, beginner-friendly command-line Python application built for the CS50P Final Project. It allows users to enter marks for multiple students, calculates total marks and percentages, assigns letter grades, prints a formatted result report, and saves all student records to a CSV file (`students.csv`).

## Features

- Prompts for the number of subjects and accepts details for multiple students.
- Validates user input using `try-except` blocks to prevent crashes on non-numeric or out-of-range values.
- Calculates each student's total marks and overall percentage.
- Assigns a grade (`A`, `B`, `C`, `D`, or `Fail`) based on percentage thresholds:
  - `90% - 100%`: A
  - `80% - 89.99%`: B
  - `70% - 79.99%`: C
  - `60% - 69.99%`: D
  - Below `60%`: Fail
- Displays a formatted summary report table in the terminal.
- Exports all records to `students.csv` using Python's built-in `csv` module.

## Project Structure

- `project.py`: Contains `main()` and helper functions for input validation, grade calculation, report formatting, and CSV export.
- `app.py`: Optional local web interface using Python's built-in `http.server` module (`http://127.0.0.1:8000`).
- `test_project.py`: Contains `pytest` unit tests covering `calculate_total`, `calculate_percentage`, `assign_grade`, `format_report`, and `save_to_csv`.
- `requirements.txt`: Lists project dependencies (`pytest` for running tests; the application itself uses only the Python standard library).
- `README.md`: Documentation explaining the project, design choices, and usage.

## Design Choices

- **Standard Library Only**: The main application relies exclusively on Python's built-in functions and `csv` module so it remains lightweight and easy to understand.
- **Modular Functions**: Input gathering, calculations, grading logic, report formatting, and file saving are separated into small, single-purpose functions so the core logic can be cleanly unit-tested with `pytest`.
- **CSV Storage**: Storing records in `students.csv` provides a simple, human-readable way to persist results without requiring a database.

## How to Run and Test

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the CLI program

```bash
python project.py
```

### 3. Run the optional localhost web UI

```bash
python app.py
```

Then open `http://127.0.0.1:8000` (or `http://localhost:8000`) in your browser.

### 4. Run the tests

```bash
pytest
```
