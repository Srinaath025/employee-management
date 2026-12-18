import axios from 'axios';

const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

export async function getEmployees(search = '') {
  const response = await api.get('/employees/', {
    params: search ? { search } : undefined,
  });
  return response.data;
}

export async function createEmployee(employee) {
  const response = await api.post('/employees/', employee);
  return response.data;
}

export async function updateEmployee(id, employee) {
  const response = await api.put(`/employees/${id}/`, employee);
  return response.data;
}

export async function deleteEmployee(id) {
  await api.delete(`/employees/${id}/`);
}

export function getApiErrorMessage(error) {
  const data = error.response?.data;
  if (!data) {
    return 'Could not connect to the server. Check that the Django API is running.';
  }
  if (typeof data.detail === 'string') {
    return data.detail;
  }
  return 'Please review the highlighted fields and try again.';
}
