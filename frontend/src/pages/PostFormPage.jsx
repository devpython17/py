import React, { useState, useEffect } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import api from '../api/axios';

function PostFormPage() {
  // useParams reads the URL — if URL is /edit/5, then id = "5"
  // If URL is /create, then id = undefined
  const { id } = useParams();
  const navigate = useNavigate();

  const [form, setForm] = useState({ title: '', content: '' });
  const [error, setError] = useState('');

  useEffect(() => {
    if (id) {
      // If we're editing, load the existing post's data to pre-fill the form
      api.get(`/posts/${id}/`).then((res) => {
        setForm({ title: res.data.title, content: res.data.content });
      }).catch(() => {
        setError('Failed to load post.');
      });
    }
  }, [id]);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    try {
      if (id) {
        // PUT request updates an existing post
        await api.put(`/posts/${id}/`, form);
      } else {
        // POST request creates a new post
        await api.post('/posts/', form);
      }
      navigate('/'); // Go back to home after saving
    } catch (e) {
      if (e.response?.status === 401) {
        setError('You must be logged in to create/edit posts.');
      } else if (e.response?.status === 403) {
        setError('You can only edit your own posts.');
      } else {
        setError('Failed to save post. Please try again.');
      }
    }
  };

  return (
    <div className="post-form">
      {/* Show "Edit Post" if editing, "Create Post" if creating */}
      <h2>{id ? 'Edit Post' : 'Create Post'}</h2>

      {error && <p className="error">{error}</p>}

      <form onSubmit={handleSubmit}>
        <input
          name="title"
          placeholder="Title"
          value={form.title}
          onChange={handleChange}
          required
        />
        <textarea
          name="content"
          placeholder="Write your blog content here..."
          value={form.content}
          onChange={handleChange}
          rows={10}
          required
        />
        <div className="form-actions">
          <button type="submit">Save</button>
          <button type="button" onClick={() => navigate('/')}>Cancel</button>
        </div>
      </form>
    </div>
  );
}

export default PostFormPage;
