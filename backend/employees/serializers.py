import re

from django.utils import timezone
from rest_framework import serializers

from .constants import ALLOWED_DEPARTMENTS
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    employee_code = serializers.CharField(max_length=30, validators=[])
    department = serializers.ChoiceField(choices=ALLOWED_DEPARTMENTS)

    class Meta:
        model = Employee
        fields = (
            'id',
            'employee_code',
            'full_name',
            'email',
            'mobile',
            'department',
            'joining_date',
            'salary',
        )
        read_only_fields = ('id',)

    def validate_employee_code(self, value):
        value = value.strip().upper()
        if not re.fullmatch(r'[A-Z0-9-]+', value):
            raise serializers.ValidationError(
                'Employee ID may contain only letters, numbers, and hyphens.'
            )

        matching_codes = Employee.objects.filter(employee_code__iexact=value)
        if self.instance:
            matching_codes = matching_codes.exclude(pk=self.instance.pk)
        if matching_codes.exists():
            raise serializers.ValidationError(
                'An employee with this ID already exists.'
            )
        return value

    def validate_full_name(self, value):
        value = value.strip()
        if not re.fullmatch(r'[A-Za-z]+(?: [A-Za-z]+)*', value):
            raise serializers.ValidationError(
                'Name must contain only alphabets and spaces.'
            )

        current_name = (
            self.instance.full_name.strip().casefold()
            if self.instance
            else None
        )
        if current_name != value.casefold():
            matching_names = Employee.objects.filter(full_name__iexact=value)
            if self.instance:
                matching_names = matching_names.exclude(pk=self.instance.pk)
            if matching_names.exists():
                raise serializers.ValidationError(
                    'An employee with this name already exists.'
                )

        return value

    def validate_mobile(self, value):
        if not re.fullmatch(r'[0-9]{10}', value):
            raise serializers.ValidationError(
                'Mobile number must contain exactly 10 digits.'
            )
        return value

    def validate_joining_date(self, value):
        if value > timezone.localdate():
            raise serializers.ValidationError(
                'Joining date cannot be in the future.'
            )
        return value

    def validate_salary(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Salary must be greater than zero.'
            )
        return value
