
from django.db import models


class Employee(models.Model):

    employee_code = models.CharField(max_length=30, unique=True)

    full_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    mobile = models.CharField(max_length=10)

    department = models.CharField(max_length=100)

    joining_date = models.DateField()

    salary = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.full_name
