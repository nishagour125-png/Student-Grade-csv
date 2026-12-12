import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from project import assign_grade, calculate_percentage, calculate_total, save_to_csv

HOST = "127.0.0.1"
PORT = 8000
CSV_FILE = "students.csv"
STUDENTS = []


def parse_marks(raw_marks):
    """Parse a comma-separated string of marks into a list of floats."""
    parts = [part.strip() for part in raw_marks.split(",") if part.strip()]
    if not parts:
        raise ValueError("Please enter at least one subject mark.")

    marks = []
    for part in parts:
        mark = float(part)
        if mark < 0 or mark > 100:
            raise ValueError("Each mark must be between 0 and 100.")
        marks.append(mark)
    return marks


def render_page(error_message="", success_message=""):
    """Render the HTML page for the Student Grade Calculator."""
    error_html = (
        f'<div class="alert error">{html.escape(error_message)}</div>'
        if error_message
        else ""
    )
    success_html = (
        f'<div class="alert success">{html.escape(success_message)}</div>'
        if success_message
        else ""
    )

    if STUDENTS:
        rows = []
        for student in STUDENTS:
            marks_text = ", ".join(f"{m:g}" for m in student["marks"])
            grade_class = "fail" if student["grade"] == "Fail" else "pass"
            rows.append(
                f"<tr>"
                f"<td>{html.escape(student['name'])}</td>"
                f"<td>{html.escape(marks_text)}</td>"
                f"<td>{student['total']:.2f}</td>"
                f"<td>{student['percentage']:.2f}%</td>"
                f"<td><span class='badge {grade_class}'>{html.escape(student['grade'])}</span></td>"
                f"</tr>"
            )
        table_html = f"""
        <table>
            <thead>
                <tr>
                    <th>Name</th>
                    <th>Marks</th>
                    <th>Total</th>
                    <th>Percentage</th>
                    <th>Grade</th>
                </tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
        """
    else:
        table_html = '<p class="empty">No students added yet. Use the form above to add a student.</p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Grade Calculator</title>
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background: #f4f6f9;
            color: #1f2937;
            margin: 0;
            padding: 32px 16px;
        }}
        .container {{
            max-width: 780px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 12px;
            padding: 28px;
            box-shadow: 0 4px 18px rgba(0, 0, 0, 0.08);
        }}
        h1 {{
            margin: 0 0 6px;
            font-size: 1.75rem;
        }}
        .subtitle {{
            margin: 0 0 22px;
            color: #6b7280;
            font-size: 0.95rem;
        }}
        .form-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
            margin-bottom: 14px;
        }}
        @media (max-width: 600px) {{
            .form-grid {{ grid-template-columns: 1fr; }}
        }}
        label {{
            display: block;
            font-weight: 600;
            margin-bottom: 6px;
            font-size: 0.9rem;
        }}
        input[type="text"] {{
            width: 100%;
            padding: 10px 12px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 0.95rem;
        }}
        input[type="text"]:focus {{
            outline: none;
            border-color: #2563eb;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
        }}
        .actions {{
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 22px;
        }}
        button {{
            padding: 10px 18px;
            border: none;
            border-radius: 8px;
            font-size: 0.95rem;
            font-weight: 600;
            cursor: pointer;
        }}
        .btn-primary {{
            background: #2563eb;
            color: #ffffff;
        }}
        .btn-primary:hover {{ background: #1d4ed8; }}
        .btn-secondary {{
            background: #e5e7eb;
            color: #374151;
        }}
        .btn-secondary:hover {{ background: #d1d5db; }}
        .alert {{
            padding: 11px 14px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 0.92rem;
        }}
        .alert.error {{
            background: #fee2e2;
            color: #991b1b;
            border: 1px solid #fecaca;
        }}
        .alert.success {{
            background: #dcfce7;
            color: #166534;
            border: 1px solid #bbf7d0;
        }}
        h2 {{
            margin: 10px 0 12px;
            font-size: 1.2rem;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            text-align: left;
            padding: 10px 12px;
            border-bottom: 1px solid #e5e7eb;
        }}
        th {{
            background: #f9fafb;
            font-size: 0.85rem;
            text-transform: uppercase;
            color: #4b5563;
        }}
        .badge {{
            display: inline-block;
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 700;
        }}
        .badge.pass {{
            background: #dbeafe;
            color: #1e40af;
        }}
        .badge.fail {{
            background: #fee2e2;
            color: #991b1b;
        }}
        .empty {{
            color: #6b7280;
            font-style: italic;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Student Grade Calculator</h1>
        <p class="subtitle">CS50P Final Project &bull; Running on localhost:{PORT}</p>

        {error_html}
        {success_html}

        <form method="POST" action="/add">
            <div class="form-grid">
                <div>
                    <label for="name">Student Name</label>
                    <input type="text" id="name" name="name" placeholder="e.g. Alice" required>
                </div>
                <div>
                    <label for="marks">Marks (comma-separated, 0-100)</label>
                    <input type="text" id="marks" name="marks" placeholder="e.g. 85, 92, 78" required>
                </div>
            </div>
            <div class="actions">
                <button type="submit" class="btn-primary">Add Student &amp; Save CSV</button>
            </div>
        </form>

        <form method="POST" action="/clear" class="actions">
            <button type="submit" class="btn-secondary">Clear Current List</button>
        </form>

        <h2>Result Report</h2>
        {table_html}
    </div>
</body>
</html>
"""


class GradeCalculatorHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the Student Grade Calculator web UI."""

    def send_html(self, content, status=200):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            self.send_html(render_page())
        else:
            self.send_html("<h1>404 Not Found</h1>", status=404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length).decode("utf-8")
        data = parse_qs(raw_body)

        if self.path == "/add":
            name = data.get("name", [""])[0].strip()
            raw_marks = data.get("marks", [""])[0].strip()

            if not name:
                self.send_html(render_page(error_message="Student name cannot be empty."))
                return

            try:
                marks = parse_marks(raw_marks)
                total = calculate_total(marks)
                percentage = calculate_percentage(total, len(marks))
                grade = assign_grade(percentage)

                STUDENTS.append(
                    {
                        "name": name,
                        "marks": marks,
                        "total": total,
                        "percentage": percentage,
                        "grade": grade,
                    }
                )
                save_to_csv(STUDENTS, CSV_FILE)
                self.send_html(
                    render_page(
                        success_message=f"Added {name} (Grade: {grade}) and saved to {CSV_FILE}."
                    )
                )
            except ValueError as error:
                self.send_html(render_page(error_message=str(error)))
            except OSError as error:
                self.send_html(render_page(error_message=f"Could not save CSV: {error}"))
        elif self.path == "/clear":
            STUDENTS.clear()
            self.send_html(render_page(success_message="Cleared the student list."))
        else:
            self.send_html("<h1>404 Not Found</h1>", status=404)

    def log_message(self, format, *args):
        """Keep server console output clean."""
        return


def run_server():
    """Start the built-in localhost HTTP server."""
    HTTPServer.allow_reuse_address = True
    server = HTTPServer((HOST, PORT), GradeCalculatorHandler)
    print(f"Student Grade Calculator running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()


if __name__ == "__main__":
    run_server()
