
import re
from datetime import date
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

from .models import Employee
from .constants import ALLOWED_DEPARTMENTS


# Common validation function
def validate_employee_data(full_name, email, mobile,
                           department, joining_date, salary):

    # Check mandatory fields
    if not all([
        full_name,
        email,
        mobile,
        department,
        joining_date,
        salary
    ]):
        raise ValueError("All fields are mandatory.")

    # Validate employee name
    if not re.fullmatch(r"[A-Za-z]+(?: [A-Za-z]+)*", full_name):
        raise ValueError(
            "Name must contain only alphabets and spaces."
        )

    # Validate email
    try:
        validate_email(email)
    except ValidationError:
        raise ValueError("Enter a valid email address.")

    # Validate mobile number
    if not re.fullmatch(r"[0-9]{10}", mobile):
        raise ValueError(
            "Mobile number must contain exactly 10 digits."
        )

    # Validate department
    if department not in ALLOWED_DEPARTMENTS:
        raise ValueError("Please select a valid department.")

    # Validate joining date
    try:
        joining_date = date.fromisoformat(joining_date)

        if joining_date > date.today():
            raise ValueError(
                "Joining date cannot be in the future."
            )

    except ValueError:
        raise ValueError("Enter a valid joining date.")

    # Validate salary
    try:
        salary = Decimal(salary)

        if not salary.is_finite() or salary <= 0:
            raise ValueError("Salary must be greater than zero.")

    except InvalidOperation:
        raise ValueError("Enter a valid salary.")

    return joining_date, salary


# Display employees and search by name
def employee_list(request):

    search = request.GET.get("search", "").strip()

    employees = Employee.objects.all().order_by("-id")

    if search:
        employees = employees.filter(
            full_name__icontains=search
        )

    total_employees = Employee.objects.count()

    context = {
        "employees": employees,
        "search": search,
        "total_employees": total_employees
    }

    return render(request, "index.html", context)


# Register a new employee
def add_employee(request):

    if request.method == "POST":

        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        department = request.POST.get("department", "").strip()
        joining_date = request.POST.get("joining_date", "").strip()
        salary = request.POST.get("salary", "").strip()

        try:
            joining_date, salary = validate_employee_data(
                full_name,
                email,
                mobile,
                department,
                joining_date,
                salary
            )

            Employee.objects.create(
                full_name=full_name,
                email=email,
                mobile=mobile,
                department=department,
                joining_date=joining_date,
                salary=salary
            )

            messages.success(
                request,
                "Employee registered successfully!"
            )

            return redirect("employee_list")

        except ValueError as error:
            messages.error(request, str(error))

        except IntegrityError:
            messages.error(
                request,
                "This email is already registered."
            )

    return render(
        request,
        "add_employee.html",
        {"departments": ALLOWED_DEPARTMENTS}
    )


# Edit employee details
def edit_employee(request, employee_id):

    employee = get_object_or_404(Employee, id=employee_id)

    if request.method == "POST":

        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        department = request.POST.get("department", "").strip()
        joining_date = request.POST.get("joining_date", "").strip()
        salary = request.POST.get("salary", "").strip()

        try:
            joining_date, salary = validate_employee_data(
                full_name,
                email,
                mobile,
                department,
                joining_date,
                salary
            )

            employee.full_name = full_name
            employee.email = email
            employee.mobile = mobile
            employee.department = department
            employee.joining_date = joining_date
            employee.salary = salary

            with transaction.atomic():
                employee.save()

            messages.success(
                request,
                "Employee updated successfully!"
            )

            return redirect("employee_list")

        except ValueError as error:
            messages.error(request, str(error))

        except IntegrityError:
            messages.error(
                request,
                "This email is already registered with another employee."
            )

    context = {
        "employee": employee,
        "departments": ALLOWED_DEPARTMENTS
    }

    return render(request, "edit_employee.html", context)


# Delete employee
def delete_employee(request, employee_id):

    if request.method == "POST":

        employee = get_object_or_404(Employee, id=employee_id)

        employee.delete()

        messages.success(
            request,
            "Employee deleted successfully!"
        )

    return redirect("employee_list")
