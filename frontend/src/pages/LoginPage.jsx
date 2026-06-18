import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';

function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();

  // form state — stores what the user types
  const [form, setForm] = useState({ username: '', password: '' });
  const [error, setError] = useState('');

  // Called on every keystroke in an input field
  // e.target.name is the input's name attribute, e.target.value is what was typed
  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault(); // Prevent the browser from refreshing the page on form submit
    setError('');
    try {
      const res = await api.post('/auth/login/', form);
      // res.data contains: { token: "abc...", user: { id, username, email } }
      login(res.data.user, res.data.token); // Save to AuthContext + localStorage
      navigate('/'); // Redirect to home page
    } catch (e) {
      setError('Invalid username or password.');
    }
  };

  return (
    <div className="auth-form">
      <h2>Login</h2>
      {error && <p className="error">{error}</p>}
      <form onSubmit={handleSubmit}>
        <input
          name="username"
          placeholder="Username"
          value={form.username}
          onChange={handleChange}
          required
        />
        <input
          type="password"
          name="password"
          placeholder="Password"
          value={form.password}
          onChange={handleChange}
          required
        />
        <button type="submit">Login</button>
      </form>
      <p>New user? <Link to="/register">Register here</Link></p>
    </div>
  );
}

export default LoginPage;
