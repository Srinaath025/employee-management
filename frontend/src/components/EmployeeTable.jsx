import React, { useState, useEffect } from 'react';

function formatSalary(salary) {
  return new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: 'INR',
    minimumFractionDigits: 2,
  }).format(Number(salary));
}

export default function EmployeeTable({
  employees,
  isLoading,
  hasSearch,
  onEdit,
  onDelete,
}) {
  if (isLoading) {
    return (
      <div className="table-state" role="status">
        <span className="spinner" />
        Loading employee records...
      </div>
    );
  }

  if (employees.length === 0) {
    return (
      <div className="table-state empty-state">
        <span className="empty-icon" aria-hidden="true">
          ◌
        </span>
        <h3>{hasSearch ? 'No matching employees' : 'No employees yet'}</h3>
        <p>
          {hasSearch
            ? 'Try another name or clear the search.'
            : 'Add your first employee to get started.'}
        </p>
      </div>
    );
  }

  return (
    <div className="table-scroll">
      <table className="employee-table">
        <thead>
          <tr>
            <th scope="col">Employee</th>
            <th scope="col">Contact</th>
            <th scope="col">Department</th>
            <th scope="col">Joining date</th>
            <th scope="col" className="salary-cell">
              Salary
            </th>
            <th scope="col">Actions</th>
          </tr>
        </thead>
        <tbody>
          {employees.map((employee) => (
            <tr key={employee.id}>
              <td>
                <div className="employee-identity">
                  <span className="avatar" aria-hidden="true">
                    {employee.full_name.charAt(0).toUpperCase()}
                  </span>
                  <span>
                    <strong>{employee.full_name}</strong>
                    <small>{employee.employee_code}</small>
                  </span>
                </div>
              </td>
              <td>
                <span className="contact-email">{employee.email}</span>
                <small className="contact-mobile">{employee.mobile}</small>
              </td>
              <td>
                <span className="department-badge">{employee.department}</span>
              </td>
              <td>{employee.joining_date}</td>
              <td className="salary-cell">{formatSalary(employee.salary)}</td>
              <td>
                <div className="row-actions">
                  <button
                    className="text-button"
                    type="button"
                    onClick={() => onEdit(employee)}
                    aria-label={`Edit ${employee.full_name}`}
                  >
                    Edit
                  </button>
                  <button
                    className="text-button text-button-danger"
                    type="button"
                    onClick={() => onDelete(employee)}
                    aria-label={`Delete ${employee.full_name}`}
                  >
                    Delete
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
