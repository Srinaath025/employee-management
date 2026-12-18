import React, { useCallback, useEffect, useState } from 'react';
import DeleteConfirmation from './DeleteConfirmation.jsx';
import EmployeeForm from './EmployeeForm.jsx';
import EmployeeTable from './EmployeeTable.jsx';
import SearchBar from './SearchBar.jsx';
import {
  createEmployee,
  deleteEmployee,
  getApiErrorMessage,
  getEmployees,
  updateEmployee,
} from '../services/employeeService.js';

export default function Dashboard() {
  const [employees, setEmployees] = useState([]);
  const [searchInput, setSearchInput] = useState('');
  const [activeSearch, setActiveSearch] = useState('');
  const [isLoading, setIsLoading] = useState(true);
  const [isDeleting, setIsDeleting] = useState(false);
  const [loadError, setLoadError] = useState('');
  const [notice, setNotice] = useState(null);
  const [formState, setFormState] = useState(null);
  const [employeeToDelete, setEmployeeToDelete] = useState(null);

  const refreshEmployees = useCallback(async (search = '') => {
    setIsLoading(true);
    setLoadError('');
    try {
      setEmployees(await getEmployees(search));
    } catch (error) {
      setLoadError(getApiErrorMessage(error));
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    refreshEmployees();
  }, [refreshEmployees]);

  async function handleSearch(search) {
    setActiveSearch(search);
    setSearchInput(search);
    await refreshEmployees(search);
  }

  function clearSearch() {
    setSearchInput('');
    setActiveSearch('');
    refreshEmployees('');
  }

  async function handleSave(employeeData, employeeId) {
    if (employeeId) {
      await updateEmployee(employeeId, employeeData);
    } else {
      await createEmployee(employeeData);
    }
    setNotice({
      type: 'success',
      message: employeeId
        ? 'Employee details updated successfully.'
        : 'Employee added successfully.',
    });
    await refreshEmployees(activeSearch);
  }

  async function handleDelete() {
    if (!employeeToDelete) {
      return;
    }
    setIsDeleting(true);
    try {
      await deleteEmployee(employeeToDelete.id);
      setEmployeeToDelete(null);
      setNotice({
        type: 'success',
        message: `${employeeToDelete.full_name} was deleted.`,
      });
      await refreshEmployees(activeSearch);
    } catch (error) {
      setNotice({ type: 'error', message: getApiErrorMessage(error) });
      setEmployeeToDelete(null);
    } finally {
      setIsDeleting(false);
    }
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <a className="brand" href="/" aria-label="PeopleDesk home">
          <span className="brand-mark">P</span>
          <span>
            <strong>PeopleDesk</strong>
            <small>TEAM ADMIN</small>
          </span>
        </a>
        <div className="sidebar-section-label">WORKSPACE</div>
        <nav className="side-nav" aria-label="Main navigation">
          <a className="nav-link nav-link-active" href="#employees">
            <span aria-hidden="true">▦</span>
            Employees
          </a>
        </nav>

      </aside>

      <main className="main-content" id="employees">
        <header className="topbar">
          <span className="breadcrumb">Workspace <span>/</span> Employees</span>
          <span className="admin-pill">
            <span className="admin-avatar">A</span>
            Administrator
          </span>
        </header>

        <section className="page-content">
          <div className="page-heading">
            <div>
              <p className="eyebrow">PEOPLE OPERATIONS</p>
              <h1>Employees</h1>
              <p className="page-description">
                Manage your people, all in one place.
              </p>
            </div>
            <button
              className="button button-primary add-button"
              type="button"
              onClick={() => setFormState({ employee: null })}
            >
              <span aria-hidden="true">＋</span> Add employee
            </button>
          </div>

          {notice && (
            <div className={`notice notice-${notice.type}`} role="status">
              <span>{notice.message}</span>
              <button
                type="button"
                onClick={() => setNotice(null)}
                aria-label="Dismiss notification"
              >
                ×
              </button>
            </div>
          )}

          {loadError && (
            <div className="notice notice-error" role="alert">
              <span>{loadError}</span>
              <button
                className="button button-quiet retry-button"
                type="button"
                onClick={() => refreshEmployees(activeSearch)}
              >
                Retry
              </button>
            </div>
          )}

          <section className="directory-panel" aria-labelledby="directory-title">
            <div className="directory-header">
              <div>
                <h2 id="directory-title">Employee directory</h2>
                <p>View and manage your employee records.</p>
              </div>
              <SearchBar
                value={searchInput}
                onChange={setSearchInput}
                onSearch={handleSearch}
                onClear={clearSearch}
              />
            </div>

            <EmployeeTable
              employees={employees}
              isLoading={isLoading}
              hasSearch={Boolean(activeSearch)}
              onEdit={(employee) => setFormState({ employee })}
              onDelete={setEmployeeToDelete}
            />
            <div className="table-footer">
              <span>
                Showing {employees.length} {employees.length === 1 ? 'employee' : 'employees'}
                {activeSearch ? ' matching your search' : ''}
              </span>
            </div>
          </section>
        </section>
      </main>

      {formState && (
        <EmployeeForm
          key={formState.employee?.id ?? 'new-employee'}
          employee={formState.employee}
          onClose={() => setFormState(null)}
          onSave={handleSave}
        />
      )}
      <DeleteConfirmation
        employee={employeeToDelete}
        isDeleting={isDeleting}
        onCancel={() => setEmployeeToDelete(null)}
        onConfirm={handleDelete}
      />
    </div>
  );
}
