import React, { useCallback, useEffect, useState } from 'react';
import { getApiErrorMessage } from '../services/employeeService.js';

const DEPARTMENTS = [
  'AI & Data Science',
  'IT',
  'HR',
  'Finance',
  'Marketing',
  'Sales',
];

function localDateString(date) {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${year}-${month}-${day}`;
}

function employeeToForm(employee) {
  return {
    employee_code: employee?.employee_code ?? '',
    full_name: employee?.full_name ?? '',
    email: employee?.email ?? '',
    mobile: employee?.mobile ?? '',
    department: employee?.department ?? '',
    joining_date: employee?.joining_date ?? '',
    salary: employee?.salary ?? '',
  };
}

export default function EmployeeForm({
  employee,
  onClose,
  onSave,
}) {
  const [form, setForm] = useState(() => employeeToForm(employee));
  const [fieldErrors, setFieldErrors] = useState({});
  const [formError, setFormError] = useState('');
  const [isSaving, setIsSaving] = useState(false);
  const isEditing = Boolean(employee);
  const maxJoiningDate = localDateString(new Date());

  function updateField(event) {
    const { name, value } = event.target;
    const fieldValue = name === 'employee_code' ? value.toUpperCase() : value;
    setForm((current) => ({ ...current, [name]: fieldValue }));
    setFieldErrors((current) => ({ ...current, [name]: undefined }));
    setFormError('');
  }

  async function handleSubmit(event) {
    event.preventDefault();
    setFieldErrors({});
    setFormError('');
    setIsSaving(true);

    try {
      await onSave(form, employee?.id);
      onClose();
    } catch (error) {
      const data = error.response?.data;
      if (data && typeof data === 'object') {
        const nextFieldErrors = {};
        Object.entries(data).forEach(([field, messages]) => {
          if (Array.isArray(messages)) {
            nextFieldErrors[field] = messages.join(' ');
          } else if (typeof messages === 'string') {
            nextFieldErrors[field] = messages;
          }
        });
        setFieldErrors(nextFieldErrors);
      }
      setFormError(getApiErrorMessage(error));
    } finally {
      setIsSaving(false);
    }
  }

  function fieldError(name) {
    return fieldErrors[name] ? (
      <span className="field-error" id={`${name}-error`}>
        {fieldErrors[name]}
      </span>
    ) : null;
  }

  return (
    <div className="modal-backdrop" onMouseDown={onClose}>
      <section
        className="form-dialog"
        role="dialog"
        aria-modal="true"
        aria-labelledby="employee-form-title"
        onMouseDown={(event) => event.stopPropagation()}
      >
        <div className="dialog-heading">
          <div>
            <p className="eyebrow">{isEditing ? 'EMPLOYEE DETAILS' : 'NEW RECORD'}</p>
            <h2 id="employee-form-title">
              {isEditing ? 'Edit employee' : 'Add employee'}
            </h2>
            <p className="dialog-description">
              {isEditing
                ? 'Update the employee ID or details below.'
                : 'Enter a unique employee ID and the employee details.'}
            </p>
          </div>
          <button
            className="icon-button"
            type="button"
            onClick={onClose}
            aria-label="Close form"
          >
            ×
          </button>
        </div>

        <form className="employee-form" onSubmit={handleSubmit}>
          {formError && (
            <div className="form-error" role="alert">
              {formError}
            </div>
          )}

          <div className="form-grid">
            <label className="form-field">
              <span>Employee ID</span>
              <input
                name="employee_code"
                type="text"
                value={form.employee_code}
                onChange={updateField}
                placeholder="e.g. EMP-2026-001"
                maxLength={30}
                pattern="[A-Za-z0-9-]+"
                title="Use letters, numbers, and hyphens only."
                required
                aria-invalid={Boolean(fieldErrors.employee_code)}
                aria-describedby={
                  fieldErrors.employee_code ? 'employee_code-error' : undefined
                }
              />
              {fieldError('employee_code')}
            </label>

            <label className="form-field">
              <span>Full name</span>
              <input
                name="full_name"
                value={form.full_name}
                onChange={updateField}
                placeholder="e.g. Alex Morgan"
                pattern="[A-Za-z]+(?: [A-Za-z]+)*"
                title="Use letters and spaces only."
                required
                aria-invalid={Boolean(fieldErrors.full_name)}
                aria-describedby={fieldErrors.full_name ? 'full_name-error' : undefined}
              />
              {fieldError('full_name')}
            </label>

            <label className="form-field">
              <span>Email address</span>
              <input
                name="email"
                type="email"
                value={form.email}
                onChange={updateField}
                placeholder="alex@company.com"
                required
                aria-invalid={Boolean(fieldErrors.email)}
                aria-describedby={fieldErrors.email ? 'email-error' : undefined}
              />
              {fieldError('email')}
            </label>

            <label className="form-field">
              <span>Mobile number</span>
              <input
                name="mobile"
                type="tel"
                inputMode="numeric"
                value={form.mobile}
                onChange={updateField}
                placeholder="10-digit number"
                maxLength={10}
                pattern="[0-9]{10}"
                title="Enter exactly 10 digits."
                required
                aria-invalid={Boolean(fieldErrors.mobile)}
                aria-describedby={fieldErrors.mobile ? 'mobile-error' : undefined}
              />
              {fieldError('mobile')}
            </label>

            <label className="form-field">
              <span>Department</span>
              <select
                name="department"
                value={form.department}
                onChange={updateField}
                required
                aria-invalid={Boolean(fieldErrors.department)}
                aria-describedby={
                  fieldErrors.department ? 'department-error' : undefined
                }
              >
                <option value="" disabled>
                  Select a department
                </option>
                {DEPARTMENTS.map((department) => (
                  <option key={department} value={department}>
                    {department}
                  </option>
                ))}
              </select>
              {fieldError('department')}
            </label>

            <label className="form-field">
              <span>Joining date</span>
              <input
                name="joining_date"
                type="date"
                value={form.joining_date}
                onChange={updateField}
                max={maxJoiningDate}
                required
                aria-invalid={Boolean(fieldErrors.joining_date)}
                aria-describedby={
                  fieldErrors.joining_date ? 'joining_date-error' : undefined
                }
              />
              {fieldError('joining_date')}
            </label>

            <label className="form-field">
              <span>Monthly salary (INR)</span>
              <div className="salary-input">
                <span aria-hidden="true">₹</span>
                <input
                  name="salary"
                  type="number"
                  min="0.01"
                  step="0.01"
                  value={form.salary}
                  onChange={updateField}
                  placeholder="e.g. 65000.00"
                  required
                  aria-invalid={Boolean(fieldErrors.salary)}
                  aria-describedby={fieldErrors.salary ? 'salary-error' : undefined}
                />
              </div>
              {fieldError('salary')}
            </label>
          </div>

          <div className="dialog-actions">
            <button
              className="button button-quiet"
              type="button"
              onClick={onClose}
              disabled={isSaving}
            >
              Cancel
            </button>
            <button className="button button-primary" type="submit" disabled={isSaving}>
              {isSaving ? 'Saving...' : isEditing ? 'Save changes' : 'Add employee'}
            </button>
          </div>
        </form>
      </section>
    </div>
  );
}
