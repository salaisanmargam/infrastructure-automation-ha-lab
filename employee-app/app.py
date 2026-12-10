
import os
import socket
import psycopg2
from flask import Flask, request, redirect, url_for, render_template_string
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "employee-db"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "employee_db"),
    "user": os.getenv("DB_USER", "employee_user"),
    "password": os.environ["DB_PASSWORD"]
}

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)


def initialize_database():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    department VARCHAR(100) NOT NULL,
                    email VARCHAR(150) NOT NULL
                )
            """)
        conn.commit()
    finally:
        conn.close()


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Employee Management System</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            margin: 0;
            padding: 30px;
        }
        .container {
            max-width: 850px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
        }
        h1 { color: #1e3a8a; }
        input {
            padding: 10px;
            margin: 5px;
            border: 1px solid #cbd5e1;
            border-radius: 5px;
        }
        button {
            padding: 10px 18px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        table {
            width: 100%;
            margin-top: 25px;
            border-collapse: collapse;
        }
        th, td {
            padding: 12px;
            border-bottom: 1px solid #ddd;
            text-align: left;
        }
        th { background: #e2e8f0; }
        .delete {
            color: #dc2626;
            text-decoration: none;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Employee Management System</h1>
    <p>Infrastructure Automation and High Availability Lab</p>
    <p>Database: Shared PostgreSQL</p>
    <p>Application Instance: {{ instance_id }}</p>

    <h2>Add Employee</h2>
    <form method="POST" action="/add">
        <input type="text" name="name" placeholder="Employee Name" required>
        <input type="text" name="department" placeholder="Department" required>
        <input type="email" name="email" placeholder="Email Address" required>
        <button type="submit">Add Employee</button>
    </form>

    <h2>Employee Records</h2>
    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Department</th>
            <th>Email</th>
            <th>Action</th>
        </tr>
        {% for employee in employees %}
        <tr>
            <td>{{ employee[0] }}</td>
            <td>{{ employee[1] }}</td>
            <td>{{ employee[2] }}</td>
            <td>{{ employee[3] }}</td>
            <td>
                <a class="delete" href="/delete/{{ employee[0] }}">Delete</a>
            </td>
        </tr>
        {% endfor %}
    </table>
    <p>Total Employees: {{ employees|length }}</p>
</div>
</body>
</html>
"""


@app.route("/")
def home():
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT id, name, department, email
                FROM employees
                ORDER BY id
            """)
            employees = cursor.fetchall()
    finally:
        conn.close()

    return render_template_string(
    HTML,
    employees=employees,
    instance_id=socket.gethostname()
)


@app.route("/add", methods=["POST"])
def add_employee():
    name = request.form.get("name", "").strip()
    department = request.form.get("department", "").strip()
    email = request.form.get("email", "").strip()

    if name and department and email:
        conn = get_db_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO employees (name, department, email)
                    VALUES (%s, %s, %s)
                    """,
                    (name, department, email)
                )
            conn.commit()
        finally:
            conn.close()

    return redirect(url_for("home"))


@app.route("/delete/<int:employee_id>")
def delete_employee(employee_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "DELETE FROM employees WHERE id = %s",
                (employee_id,)
            )
        conn.commit()
    finally:
        conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)

