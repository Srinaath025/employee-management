import re
import sqlite3
from contextlib import closing

from flask import Blueprint, flash, redirect, render_template, request, url_for

from backend.database import get_db_connection


employee_bp = Blueprint("employees", __name__)


@employee_bp.route("/")
def index():
    search = request.args.get("search", "").strip()
    with closing(get_db_connection()) as connection:
        employees = connection.execute(
            """
            SELECT * FROM employees
            WHERE full_name LIKE ?
            ORDER BY employee_id DESC
            """,
            (f"%{search}%",),
        ).fetchall()
    return render_template("index.html", employees=employees, search=search)


@employee_bp.route("/add", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        mobile = request.form.get("mobile", "").strip()
        department = request.form.get("department", "").strip()
        joining_date = request.form.get("joining_date", "").strip()
        salary = request.form.get("salary", "").strip()

        if not all((full_name, email, mobile, department, joining_date, salary)):
            flash("All fields are mandatory.", "error")
            return redirect(url_for("employees.add_employee"))

        if not re.fullmatch(r"[A-Za-z ]+", full_name):
            flash("Name must contain only alphabets and spaces.", "error")
            return redirect(url_for("employees.add_employee"))

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Enter a valid email address.", "error")
            return redirect(url_for("employees.add_employee"))

        if not re.fullmatch(r"[0-9]{10}", mobile):
            flash("Mobile number must contain exactly 10 digits.", "error")
            return redirect(url_for("employees.add_employee"))

        try:
            salary = float(salary)
            if salary <= 0:
                raise ValueError
        except ValueError:
            flash("Enter a valid positive salary.", "error")
            return redirect(url_for("employees.add_employee"))

        try:
            with closing(get_db_connection()) as connection:
                connection.execute(
                    """
                    INSERT INTO employees
                    (full_name, email, mobile, department, joining_date, salary)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (full_name, email, mobile, department, joining_date, salary),
                )
                connection.commit()
        except sqlite3.IntegrityError:
            flash("This email address is already registered.", "error")
            return redirect(url_for("employees.add_employee"))

        flash("Employee registered successfully!", "success")
        return redirect(url_for("employees.index"))

    return render_template("add_employee.html")


@employee_bp.route("/edit/<int:employee_id>", methods=["GET", "POST"])
def edit_employee(employee_id):
    with closing(get_db_connection()) as connection:
        employee = connection.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,),
        ).fetchone()

    if employee is None:
        flash("Employee not found.", "error")
        return redirect(url_for("employees.index"))

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        mobile = request.form.get("mobile", "").strip()
        department = request.form.get("department", "").strip()
        joining_date = request.form.get("joining_date", "").strip()
        salary = request.form.get("salary", "").strip()

        if not all((full_name, email, mobile, department, joining_date, salary)):
            flash("All fields are mandatory.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        if not re.fullmatch(r"[A-Za-z ]+", full_name):
            flash("Name must contain only alphabets and spaces.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            flash("Enter a valid email address.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        if not re.fullmatch(r"[0-9]{10}", mobile):
            flash("Mobile number must contain exactly 10 digits.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        try:
            salary = float(salary)
            if salary <= 0:
                raise ValueError
        except ValueError:
            flash("Enter a valid positive salary.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        try:
            with closing(get_db_connection()) as connection:
                connection.execute(
                    """
                    UPDATE employees
                    SET full_name = ?,
                        email = ?,
                        mobile = ?,
                        department = ?,
                        joining_date = ?,
                        salary = ?
                    WHERE employee_id = ?
                    """,
                    (
                        full_name,
                        email,
                        mobile,
                        department,
                        joining_date,
                        salary,
                        employee_id,
                    ),
                )
                connection.commit()
        except sqlite3.IntegrityError:
            flash("Email already belongs to another employee.", "error")
            return redirect(url_for("employees.edit_employee", employee_id=employee_id))

        flash("Employee updated successfully!", "success")
        return redirect(url_for("employees.index"))

    return render_template("edit_employee.html", employee=employee)


@employee_bp.route("/delete/<int:employee_id>", methods=["POST"])
def delete_employee(employee_id):
    with closing(get_db_connection()) as connection:
        connection.execute(
            "DELETE FROM employees WHERE employee_id = ?",
            (employee_id,),
        )
        connection.commit()

    flash("Employee deleted successfully!", "success")
    return redirect(url_for("employees.index"))
