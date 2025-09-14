import React, { useEffect, useState } from 'react';

function RoleBasedView({ role }) {
  const [data, setData] = useState([]);
  const token = localStorage.getItem('token');

  useEffect(() => {
    const fetchData = async () => {
      let endpoint = '';
      if (role === 'Admin' || role === 'Recruiter') {
        endpoint = 'jobs';
      } else if (role === 'Admin' || role === 'HiringManager') {
        endpoint = 'candidates';
      }

      if (endpoint) {
        const res = await fetch(`http://localhost:5000/${endpoint}`, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        const result = await res.json();
        setData(result[endpoint]);
      }
    };

    fetchData();
  }, [role, token]);

  return (
    <div>
      <h3>{role} View</h3>
      <ul>
        {data.map((item, idx) => (
          <li key={idx}>{item}</li>
        ))}
      </ul>
    </div>
  );
}

export default RoleBasedView;
