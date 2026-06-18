import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';

function Navbar() {
  // useAuth gives us the current user and the logout function
  const { user, logout } = useAuth();
  // useNavigate lets us redirect the user programmatically (without clicking a link)
  const navigate = useNavigate();

  const handleLogout = async () => {
    try {
      // Tell the backend to delete the token
      await api.post('/auth/logout/');
    } catch (e) {
      // Even if the API call fails, still clear local data
    }
    // Clear token and user from localStorage
    logout();
    // Send user back to home page
    navigate('/');
  };

  return (
    <nav className="navbar">
      {/* Brand logo/name — clicking it goes to home */}
      <Link to="/" className="brand">My Blog</Link>

      <div className="nav-right">
        {user ? (
          // If logged in: show username and Logout button
          <>
            <span>Hi, {user.username}</span>
            <button onClick={handleLogout}>Logout</button>
          </>
        ) : (
          // If not logged in: show Login link
          <Link to="/login">Login</Link>
        )}
      </div>
    </nav>
  );
}

export default Navbar;
