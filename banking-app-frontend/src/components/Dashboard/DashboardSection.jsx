import React from 'react';
import './Dashboard.css';

const DashboardSection = ({ title, icon, isExpanded, onToggle, onAdd, count, children }) => {
  return (
    <div className="dashboard-section">
      <div className="section-header" onClick={onToggle}>
        <div className="section-title-wrapper">
          <span className="section-icon">{icon}</span>
          <h3 className="section-title">{title}</h3>
          <span className="section-count">{count}</span>
        </div>
        <div className="section-actions">
          <button
            className="add-button"
            onClick={(e) => {
              e.stopPropagation();
              onAdd();
            }}
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
              <path d="M12 5V19M5 12H19" stroke="currentColor" strokeWidth="2" strokeLinecap="round"/>
            </svg>
            <span>Add</span>
          </button>
          <button className={`expand-button ${isExpanded ? 'expanded' : ''}`}>
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none">
              <path d="M6 9L12 15L18 9" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
          </button>
        </div>
      </div>
      {isExpanded && <div className="section-content">{children}</div>}
    </div>
  );
};

export default DashboardSection;