import React, { useState, useEffect } from 'react';
import LoginForm from './components/LoginForm';
import Dashboard from './components/Dashboard';

function App() {
  const [token, setToken] = useState(null);
  const [role, setRole] = useState(null);

  // Load token and role from localStorage on page reload
  useEffect(() => {
    const savedToken = localStorage.getItem('token');
    if (savedToken) {
      const decoded = JSON.parse(atob(savedToken.split('.')[1]));
      setToken(savedToken);
      setRole(decoded.role);
    }
  }, []);

  const handleLogin = (token, role) => {
    localStorage.setItem('token', token);
    setToken(token);
    setRole(role);
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    setToken(null);
    setRole(null);
  };

  return (
    <div>
      {!token ? (
        <LoginForm onLogin={handleLogin} />
      ) : (
        <Dashboard role={role} onLogout={handleLogout} />
      )}
    </div>
  );
}

export default App;
