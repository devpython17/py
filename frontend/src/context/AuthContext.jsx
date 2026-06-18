import React, { createContext, useContext, useState } from 'react';

// createContext creates a "global store" that any component can read from
const AuthContext = createContext();

// AuthProvider is a wrapper component that holds the login state
// We wrap the whole app in this so every component can access user info
export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    // On first load, check if a user was already saved in localStorage
    // This keeps the user logged in even after refreshing the browser page
    const saved = localStorage.getItem('user');
    return saved ? JSON.parse(saved) : null;
  });

  // Called after successful login or register
  const login = (userData, token) => {
    localStorage.setItem('token', token);           // Save token for API calls
    localStorage.setItem('user', JSON.stringify(userData)); // Save user info
    setUser(userData);
  };

  // Called when user clicks Logout
  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
  };

  return (
    // value= makes these available to any component that calls useAuth()
    <AuthContext.Provider value={{ user, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

// Custom hook — instead of importing AuthContext everywhere,
// any component just does: const { user, login, logout } = useAuth();
export function useAuth() {
  return useContext(AuthContext);
}
