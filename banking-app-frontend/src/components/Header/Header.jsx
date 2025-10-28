import React from 'react';
import './Header.css';

const Header = ({ user, onLogout }) => {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo-section">
          <div className="logo-icon">
            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M12 2L2 7V12C2 16.97 5.17 21.45 9.67 22.75C10.43 22.91 11.21 23 12 23C12.79 23 13.57 22.91 14.33 22.75C18.83 21.45 22 16.97 22 12V7L12 2Z" fill="currentColor"/>
              <path d="M12 8C10.34 8 9 9.34 9 11C9 12.66 10.34 14 12 14C13.66 14 15 12.66 15 11C15 9.34 13.66 8 12 8Z" fill="white"/>
              <path d="M12 15C9.33 15 7 16.79 7 19H17C17 16.79 14.67 15 12 15Z" fill="white"/>
            </svg>
          </div>
          <div className="logo-text">
            <h1>SecureBank</h1>
            <p>Manager Portal</p>
          </div>
        </div>
        <div className="header-actions">
          <div className="user-info">
            <div className="user-avatar">M</div>
            <div className="user-details">
              <span className="user-name">{user ? user.customer_name : 'Manager'}</span>
              <span className="user-role">{user ? user.role : 'manager'}</span>
            </div>
          </div>
          {onLogout && (
            <button className="logout-button" onClick={onLogout}>
              Logout
            </button>
          )}
        </div>
      </div>
    </header>
  );
};

export default Header;