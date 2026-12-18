import React, { useState, useEffect } from 'react';
export default function DeleteConfirmation({
  employee,
  isDeleting,
  onCancel,
  onConfirm,
}) {
  if (!employee) {
    return null;
  }

  return (
    <div className="modal-backdrop" onMouseDown={onCancel}>
      <section
        className="confirmation-dialog"
        role="alertdialog"
        aria-modal="true"
        aria-labelledby="delete-title"
        aria-describedby="delete-description"
        onMouseDown={(event) => event.stopPropagation()}
      >
        <span className="warning-icon" aria-hidden="true">
          !
        </span>
        <h2 id="delete-title">Delete employee?</h2>
        <p id="delete-description">
          This will permanently remove <strong>{employee.full_name}</strong> from
          your employee records.
        </p>
        <div className="dialog-actions">
          <button
            className="button button-quiet"
            type="button"
            onClick={onCancel}
            disabled={isDeleting}
          >
            Cancel
          </button>
          <button
            className="button button-danger"
            type="button"
            onClick={onConfirm}
            disabled={isDeleting}
          >
            {isDeleting ? 'Deleting...' : 'Delete employee'}
          </button>
        </div>
      </section>
    </div>
  );
}
