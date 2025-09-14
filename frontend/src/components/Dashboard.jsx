import React from 'react';
import RoleBasedView from './RoleBasedView';

function Dashboard({ role, onLogout }) {
  return (
    <div>
      <h2>Welcome, {role}</h2>
      <button onClick={onLogout}>Logout</button>
      <RoleBasedView role={role} />
    </div>
  );
}

export default Dashboard;
