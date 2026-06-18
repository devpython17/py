import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AuthProvider } from './context/AuthContext';
import Navbar from './components/Navbar';
import HomePage from './pages/HomePage';
import LoginPage from './pages/LoginPage';
import RegisterPage from './pages/RegisterPage';
import PostFormPage from './pages/PostFormPage';

function App() {
  return (
    // AuthProvider wraps everything so ALL components can access login/logout state
    <AuthProvider>
      {/* Router enables URL-based navigation between pages */}
      <Router>
        {/* Navbar appears on EVERY page */}
        <Navbar />
        <div className="container">
          {/* Routes: only one route is shown at a time based on the URL */}
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
            <Route path="/create" element={<PostFormPage />} />
            {/* :id is a URL parameter — used when editing a specific post */}
            <Route path="/edit/:id" element={<PostFormPage />} />
          </Routes>
        </div>
      </Router>
    </AuthProvider>
  );
}

export default App;
