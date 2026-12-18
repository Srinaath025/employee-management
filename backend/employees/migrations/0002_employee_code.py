from django.db import migrations, models


def populate_employee_codes(apps, schema_editor):
    Employee = apps.get_model('employees', 'Employee')
    database = schema_editor.connection.alias
    employees = Employee.objects.using(database)

    for employee in employees.only('pk').iterator():
        employees.filter(pk=employee.pk).update(
            employee_code=f'EMP{employee.pk:03d}'
        )


class Migration(migrations.Migration):

    dependencies = [
        ('employees', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='employee',
            name='employee_code',
            field=models.CharField(max_length=30, null=True),
        ),
        migrations.RunPython(
            populate_employee_codes,
            migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='employee',
            name='employee_code',
            field=models.CharField(max_length=30, unique=True),
        ),
    ]
