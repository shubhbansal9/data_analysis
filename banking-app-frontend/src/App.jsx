import React, { useState } from 'react';
import './App.css';
import Login from './components/Login/Login';
import Header from './components/Header/Header';
import Dashboard from './components/Dashboard/Dashboard';
import UserDashboard from './components/UserDashboard/UserDashboard';

function App() {
  const [currentUser, setCurrentUser] = useState(null);

  const handleLogin = (user) => {
    setCurrentUser(user);
  };

  const handleLogout = () => {
    setCurrentUser(null);
  };

  // If not logged in, show login screen
  if (!currentUser) {
    return <Login onLogin={handleLogin} />;
  }

  // If logged in as manager, show manager dashboard
  if (currentUser.role === 'manager') {
    return (
      <div className="App">
        <Header user={currentUser} onLogout={handleLogout} />
        <Dashboard />
      </div>
    );
  }

  // If logged in as user, show user dashboard
  return (
    <div className="App">
      <UserDashboard user={currentUser} onLogout={handleLogout} />
    </div>
  );
}

export default App;