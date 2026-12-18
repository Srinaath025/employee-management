import React, { useState, useEffect } from 'react';
export default function SearchBar({
  value,
  onChange,
  onSearch,
  onClear,
}) {
  function handleSubmit(event) {
    event.preventDefault();
    onSearch(value.trim());
  }

  return (
    <form className="search-form" onSubmit={handleSubmit} role="search">
      <label className="sr-only" htmlFor="employee-search">
        Search employees by name
      </label>
      <span className="search-icon" aria-hidden="true">
        ⌕
      </span>
      <input
        id="employee-search"
        type="search"
        placeholder="Search by employee name..."
        value={value}
        onChange={(event) => onChange(event.target.value)}
      />
      {value && (
        <button
          className="search-clear"
          type="button"
          onClick={onClear}
          aria-label="Clear search"
        >
          Clear
        </button>
      )}
      <button className="button button-dark search-submit" type="submit">
        Search
      </button>
    </form>
  );
}
