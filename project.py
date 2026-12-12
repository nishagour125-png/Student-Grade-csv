import csv


def main():
    """Run the Student Grade Calculator program."""
    print("=== Student Grade Calculator ===")

    num_subjects = get_positive_int("Enter the number of subjects: ")
    students = []

    while True:
        print("\n--- Enter Student Details ---")
        name = get_student_name()
        marks = get_student_marks(num_subjects)

        total = calculate_total(marks)
        percentage = calculate_percentage(total, num_subjects)
        grade = assign_grade(percentage)

        students.append(
            {
                "name": name,
                "marks": marks,
                "total": total,
                "percentage": percentage,
                "grade": grade,
            }
        )

        print(f"\nAdded {name}: Total = {total}, Percentage = {percentage:.2f}%, Grade = {grade}")

        another = input("\nDo you want to add another student? (y/n): ").strip().lower()
        if another not in ("y", "yes"):
            break

    print("\n" + format_report(students))

    filename = "students.csv"
    try:
        save_to_csv(students, filename)
        print(f"\nRecords saved successfully to {filename}.")
    except OSError as error:
        print(f"\nError saving records to {filename}: {error}")


def get_student_name():
    """Prompt the user for a non-empty student name."""
    while True:
        name = input("Student name: ").strip()
        if name:
            return name
        print("Invalid input. Student name cannot be empty.")


def get_positive_int(prompt):
    """Prompt the user for a positive integer using try-except."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_student_marks(num_subjects, max_marks=100):
    """Prompt the user for valid marks for each subject."""
    marks = []
    for i in range(1, num_subjects + 1):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i} (0-{max_marks}): "))
                if 0 <= mark <= max_marks:
                    marks.append(mark)
                    break
                print(f"Marks must be between 0 and {max_marks}.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
    return marks


def calculate_total(marks):
    """Return the sum of a non-empty list of marks."""
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    for mark in marks:
        if mark < 0:
            raise ValueError("Marks cannot be negative.")
    return sum(marks)


def calculate_percentage(total, num_subjects, max_marks_per_subject=100):
    """Calculate the percentage score rounded to two decimal places."""
    if num_subjects <= 0:
        raise ValueError("Number of subjects must be greater than 0.")
    if max_marks_per_subject <= 0:
        raise ValueError("Maximum marks per subject must be greater than 0.")
    max_total = num_subjects * max_marks_per_subject
    if total < 0 or total > max_total:
        raise ValueError("Total marks are out of the valid range.")
    return round((total / max_total) * 100, 2)


def assign_grade(percentage):
    """Assign a letter grade (A, B, C, D, or Fail) based on percentage."""
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100.")
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "Fail"


def format_report(students):
    """Build a formatted text report table of all student results."""
    if not students:
        return "No student records to display."

    lines = [
        "================ RESULT REPORT ================",
        f"{'Name':<20} {'Total':>8} {'Percentage':>12} {'Grade':>8}",
        "-" * 50,
    ]
    for student in students:
        lines.append(
            f"{student['name']:<20} {student['total']:>8.2f} "
            f"{student['percentage']:>11.2f}% {student['grade']:>8}"
        )
    lines.append("=" * 50)
    return "\n".join(lines)


def save_to_csv(students, filename="students.csv"):
    """Save student records to a CSV file."""
    fieldnames = ["Name", "Marks", "Total", "Percentage", "Grade"]
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            writer.writerow(
                {
                    "Name": student["name"],
                    "Marks": "; ".join(str(m) for m in student["marks"]),
                    "Total": student["total"],
                    "Percentage": student["percentage"],
                    "Grade": student["grade"],
                }
            )


if __name__ == "__main__":
    main()
