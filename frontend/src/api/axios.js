import axios from 'axios';

// Create a pre-configured axios instance
// baseURL means every request automatically starts with http://localhost:8000/api
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
});

// Interceptors run BEFORE every request is sent
// This one automatically attaches the auth token to all requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    // Django expects: Authorization: Token abc123def456...
    config.headers.Authorization = `Token ${token}`;
  }
  return config;
});

export default api;
