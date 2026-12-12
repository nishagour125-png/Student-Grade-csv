import csv
import pytest
from project import (
    assign_grade,
    calculate_percentage,
    calculate_total,
    format_report,
    save_to_csv,
)


def test_calculate_total():
    assert calculate_total([80, 90, 100]) == 270
    assert calculate_total([55.5, 44.5]) == 100.0
    assert calculate_total([0, 0, 0]) == 0

    with pytest.raises(ValueError):
        calculate_total([])

    with pytest.raises(ValueError):
        calculate_total([80, -10])


def test_calculate_percentage():
    assert calculate_percentage(270, 3) == 90.0
    assert calculate_percentage(150, 2) == 75.0
    assert calculate_percentage(250, 3) == 83.33
    assert calculate_percentage(0, 4) == 0.0

    with pytest.raises(ValueError):
        calculate_percentage(100, 0)

    with pytest.raises(ValueError):
        calculate_percentage(-10, 3)

    with pytest.raises(ValueError):
        calculate_percentage(350, 3)


def test_assign_grade():
    assert assign_grade(95) == "A"
    assert assign_grade(90) == "A"
    assert assign_grade(85) == "B"
    assert assign_grade(80) == "B"
    assert assign_grade(75) == "C"
    assert assign_grade(70) == "C"
    assert assign_grade(65) == "D"
    assert assign_grade(60) == "D"
    assert assign_grade(59.99) == "Fail"
    assert assign_grade(0) == "Fail"

    with pytest.raises(ValueError):
        assign_grade(-1)

    with pytest.raises(ValueError):
        assign_grade(101)


def test_format_report():
    assert format_report([]) == "No student records to display."

    students = [
        {
            "name": "Alice",
            "marks": [90, 95],
            "total": 185.0,
            "percentage": 92.5,
            "grade": "A",
        }
    ]
    report = format_report(students)
    assert "RESULT REPORT" in report
    assert "Alice" in report
    assert "185.00" in report
    assert "92.50%" in report
    assert "A" in report


def test_save_to_csv(tmp_path):
    csv_file = tmp_path / "test_students.csv"
    students = [
        {
            "name": "Alice",
            "marks": [90, 80],
            "total": 170,
            "percentage": 85.0,
            "grade": "B",
        },
        {
            "name": "Bob",
            "marks": [50, 40],
            "total": 90,
            "percentage": 45.0,
            "grade": "Fail",
        },
    ]

    save_to_csv(students, csv_file)

    assert csv_file.exists()
    with open(csv_file, mode="r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["Name"] == "Alice"
    assert rows[0]["Marks"] == "90; 80"
    assert rows[0]["Total"] == "170"
    assert rows[0]["Percentage"] == "85.0"
    assert rows[0]["Grade"] == "B"
    assert rows[1]["Name"] == "Bob"
    assert rows[1]["Grade"] == "Fail"
