# Employee Management System

The Django backend exposes a JSON API for employee management, backed by
SQLite. Its employee endpoints support listing, searching, creating,
retrieving, updating, and deleting records.

## Run locally

Install the backend dependencies once from the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python backend\manage.py migrate
```

Start the Django API in one PowerShell window:

```powershell
python backend\manage.py runserver
```

In a second window, install the frontend dependencies and start Vite:

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the Vite URL shown in the terminal (normally
`http://localhost:5173`). The API is available at
`http://127.0.0.1:8000/api/employees/`.
The Django root (`http://127.0.0.1:8000/`) returns a JSON service response;
the employee interface is served only by Vite.

The frontend uses Axios from `frontend/src/services/employeeService.js`.
Set `VITE_API_BASE_URL` in a `frontend/.env` file to override the default API
base URL.

## Employee API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/employees/` | List employees |
| `GET` | `/api/employees/?search=alex` | Search by full name |
| `POST` | `/api/employees/` | Create an employee |
| `GET` | `/api/employees/{id}/` | Retrieve an employee |
| `PUT` / `PATCH` | `/api/employees/{id}/` | Update an employee |
| `DELETE` | `/api/employees/{id}/` | Delete an employee |

Create and update requests use JSON fields `employee_code`, `full_name`,
`email`, `mobile`, `department`, `joining_date` (`YYYY-MM-DD`), and `salary`.
Enter a unique Employee ID containing letters, numbers, and hyphens, such as
`EMP-2026-001`. Django continues to generate its numeric database primary key
automatically. The API returns field-specific validation errors for invalid
data. The Vite development origin `http://localhost:5173` is allowed by CORS.
