import React, { useState } from 'react';
import './Login.css';
import axios from 'axios';

const Login = ({ onLogin }) => {
  const [phoneNumber, setPhoneNumber] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    
    if (!phoneNumber || phoneNumber.length !== 10) {
      setError('Please enter a valid 10-digit phone number');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post('http://localhost:5000/api/login', {
        phone_number: phoneNumber
      });

      if (response.data.success) {
        onLogin(response.data.user);
      } else {
        setError(response.data.message || 'Login failed');
      }
    } catch (err) {
      setError('Login failed. Please try again.');
    }
    setLoading(false);
  };

  const quickLogin = (phone) => {
    setPhoneNumber(phone);
  };

  return (
    <div className="login-container">
      <div className="login-box">
        <div className="login-header">
          <div className="bank-logo">
            <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M12 2L2 7V12C2 16.97 5.17 21.45 9.67 22.75C10.43 22.91 11.21 23 12 23C12.79 23 13.57 22.91 14.33 22.75C18.83 21.45 22 16.97 22 12V7L12 2Z" fill="currentColor"/>
            </svg>
          </div>
          <h1>SecureBank</h1>
          <p>Welcome Back</p>
        </div>

        <form onSubmit={handleLogin} className="login-form">
          <div className="form-group">
            <label>Phone Number</label>
            <input
              type="text"
              value={phoneNumber}
              onChange={(e) => setPhoneNumber(e.target.value)}
              placeholder="Enter 10-digit phone number"
              maxLength="10"
              disabled={loading}
            />
          </div>

          {error && <div className="error-message">{error}</div>}

          <button type="submit" className="login-button" disabled={loading}>
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <div className="demo-logins">
          <p className="demo-title">Quick Demo Login:</p>
          <div className="demo-buttons">
            <button 
              className="demo-btn manager-btn"
              onClick={() => quickLogin('1111111111')}
              type="button"
            >
              👨‍💼 Login as Manager
            </button>
            <button 
              className="demo-btn user-btn"
              onClick={() => quickLogin('9875654635')}
              type="button"
            >
              👤 Login as User (Rahul)
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Login;