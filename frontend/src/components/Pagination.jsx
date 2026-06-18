import React from 'react';

function Pagination({ currentPage, totalPages, onPageChange }) {
  // Don't render pagination if there's only 1 page
  if (totalPages <= 1) return null;

  // Create an array [1, 2, 3, ...totalPages]
  const pages = Array.from({ length: totalPages }, (_, i) => i + 1);

  return (
    <div className="pagination">
      {/* Prev button — disabled on page 1 */}
      <button
        onClick={() => onPageChange(currentPage - 1)}
        disabled={currentPage === 1}
      >
        Prev
      </button>

      {/* Number buttons — one per page */}
      {pages.map((p) => (
        <button
          key={p}
          onClick={() => onPageChange(p)}
          className={p === currentPage ? 'active' : ''}
        >
          {p}
        </button>
      ))}

      {/* Next button — disabled on last page */}
      <button
        onClick={() => onPageChange(currentPage + 1)}
        disabled={currentPage === totalPages}
      >
        Next
      </button>
    </div>
  );
}

export default Pagination;
