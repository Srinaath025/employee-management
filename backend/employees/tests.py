from rest_framework import status
from rest_framework.test import APITestCase

from .models import Employee


class EmployeeApiTests(APITestCase):
    list_url = '/api/employees/'

    def test_root_returns_api_json_not_a_frontend_page(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(response.json()['employees'], self.list_url)

    def employee_data(self, **overrides):
        data = {
            'employee_code': 'EMP-TEST-001',
            'full_name': 'Alex Morgan',
            'email': 'alex@example.com',
            'mobile': '1234567890',
            'department': 'IT',
            'joining_date': '2024-01-15',
            'salary': '65000.00',
        }
        data.update(overrides)
        return data

    def test_create_and_retrieve_employee(self):
        response = self.client.post(
            self.list_url, self.employee_data(), format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['full_name'], 'Alex Morgan')
        self.assertEqual(response.data['employee_code'], 'EMP-TEST-001')

        detail_response = self.client.get(
            f'{self.list_url}{response.data["id"]}/'
        )
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data['email'], 'alex@example.com')

    def test_employee_code_is_custom_and_database_id_remains_automatic(self):
        response = self.client.post(
            self.list_url,
            self.employee_data(employee_code='hr-2026-17', id=9999),
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['employee_code'], 'HR-2026-17')
        self.assertNotEqual(response.data['id'], 9999)
        self.assertEqual(
            response.data['id'],
            Employee.objects.get().id,
        )

    def test_search_filters_by_name_case_insensitively(self):
        Employee.objects.create(**self.employee_data())
        Employee.objects.create(**self.employee_data(
            full_name='Jamie Lee',
            email='jamie@example.com',
            employee_code='EMP-TEST-002',
        ))

        response = self.client.get(self.list_url, {'search': 'aLeX'})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['full_name'], 'Alex Morgan')

    def test_invalid_employee_data_returns_field_errors(self):
        response = self.client.post(
            self.list_url,
            self.employee_data(mobile='123', salary='0'),
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('mobile', response.data)
        self.assertIn('salary', response.data)
        self.assertEqual(Employee.objects.count(), 0)

    def test_duplicate_email_is_rejected_but_owner_can_keep_their_email(self):
        first_employee = Employee.objects.create(**self.employee_data())
        second_employee = Employee.objects.create(**self.employee_data(
            full_name='Jamie Lee',
            email='jamie@example.com',
            employee_code='EMP-TEST-002',
        ))

        duplicate_create = self.client.post(
            self.list_url,
            self.employee_data(
                employee_code='EMP-TAYLOR-003',
                full_name='Taylor Smith',
            ),
            format='json',
        )
        self.assertEqual(
            duplicate_create.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('email', duplicate_create.data)

        duplicate_update = self.client.patch(
            f'{self.list_url}{second_employee.id}/',
            {'email': first_employee.email},
            format='json',
        )
        self.assertEqual(
            duplicate_update.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('email', duplicate_update.data)

        keep_own_email = self.client.patch(
            f'{self.list_url}{first_employee.id}/',
            {'email': first_employee.email},
            format='json',
        )
        self.assertEqual(keep_own_email.status_code, status.HTTP_200_OK)
        self.assertEqual(Employee.objects.count(), 2)

    def test_duplicate_employee_code_is_rejected_on_create_and_update(self):
        first_employee = Employee.objects.create(**self.employee_data())
        second_employee = Employee.objects.create(**self.employee_data(
            full_name='Jamie Lee',
            email='jamie@example.com',
            employee_code='EMP-TEST-002',
        ))

        duplicate_create = self.client.post(
            self.list_url,
            self.employee_data(
                employee_code='emp-test-001',
                full_name='Taylor Smith',
                email='taylor@example.com',
            ),
            format='json',
        )
        self.assertEqual(
            duplicate_create.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('employee_code', duplicate_create.data)

        duplicate_update = self.client.patch(
            f'{self.list_url}{second_employee.id}/',
            {'employee_code': first_employee.employee_code},
            format='json',
        )
        self.assertEqual(
            duplicate_update.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('employee_code', duplicate_update.data)

        update_own_code = self.client.patch(
            f'{self.list_url}{first_employee.id}/',
            {'employee_code': first_employee.employee_code.lower()},
            format='json',
        )
        self.assertEqual(update_own_code.status_code, status.HTTP_200_OK)
        self.assertEqual(
            update_own_code.data['employee_code'],
            first_employee.employee_code,
        )

    def test_duplicate_name_is_rejected_case_insensitively(self):
        first_employee = Employee.objects.create(**self.employee_data())
        second_employee = Employee.objects.create(**self.employee_data(
            full_name='Jamie Lee',
            email='jamie@example.com',
            employee_code='EMP-TEST-002',
        ))

        duplicate_create = self.client.post(
            self.list_url,
            self.employee_data(
                employee_code='EMP-TAYLOR-003',
                full_name='alex morgan',
                email='taylor@example.com',
            ),
            format='json',
        )
        self.assertEqual(
            duplicate_create.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('full_name', duplicate_create.data)

        duplicate_update = self.client.patch(
            f'{self.list_url}{second_employee.id}/',
            {'full_name': 'ALEX MORGAN'},
            format='json',
        )
        self.assertEqual(
            duplicate_update.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        self.assertIn('full_name', duplicate_update.data)

        keep_own_name = self.client.patch(
            f'{self.list_url}{first_employee.id}/',
            {'full_name': ' alex morgan '},
            format='json',
        )
        self.assertEqual(keep_own_name.status_code, status.HTTP_200_OK)
        self.assertEqual(Employee.objects.count(), 2)

    def test_vite_origin_is_allowed_for_cors_preflight(self):
        response = self.client.options(
            self.list_url,
            HTTP_ORIGIN='http://localhost:5173',
            HTTP_ACCESS_CONTROL_REQUEST_METHOD='POST',
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response['Access-Control-Allow-Origin'],
            'http://localhost:5173',
        )

    def test_update_and_delete_employee(self):
        employee = Employee.objects.create(**self.employee_data())

        update_response = self.client.patch(
            f'{self.list_url}{employee.id}/',
            {'department': 'Finance'},
            format='json',
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data['department'], 'Finance')

        delete_response = self.client.delete(
            f'{self.list_url}{employee.id}/'
        )
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Employee.objects.filter(id=employee.id).exists())
