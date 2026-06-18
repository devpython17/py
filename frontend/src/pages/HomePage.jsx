import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';
import PostCard from '../components/PostCard';
import Pagination from '../components/Pagination';

function HomePage() {
  const { user } = useAuth();

  // State variables to store what we get from the API
  const [posts, setPosts] = useState([]);         // The list of posts for current page
  const [currentPage, setCurrentPage] = useState(1); // Which page we're on
  const [totalPages, setTotalPages] = useState(1);   // Total number of pages
  const [loading, setLoading] = useState(true);       // Show "Loading..." while fetching

  // useEffect runs fetchPosts whenever currentPage changes
  useEffect(() => {
    fetchPosts(currentPage);
  }, [currentPage]);

  const fetchPosts = async (page) => {
    setLoading(true);
    try {
      // GET /api/posts/?page=1
      // DRF returns: { count: 12, next: "...", previous: null, results: [...] }
      const res = await api.get(`/posts/?page=${page}`);
      setPosts(res.data.results);
      // Calculate total pages: if there are 12 posts and PAGE_SIZE=5, we need 3 pages
      setTotalPages(Math.ceil(res.data.count / 5));
    } catch (e) {
      console.error('Failed to load posts:', e);
    }
    setLoading(false);
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this post?')) return;
    try {
      await api.delete(`/posts/${id}/`);
      fetchPosts(currentPage); // Refresh the list after deleting
    } catch (e) {
      alert('Failed to delete. You can only delete your own posts.');
    }
  };

  return (
    <div>
      <div className="page-header">
        <h2>Latest posts</h2>
        {/* Only logged-in users see the "+ New post" button */}
        {user && (
          <Link to="/create" className="btn-primary">+ New post</Link>
        )}
      </div>

      {loading ? (
        <p>Loading posts...</p>
      ) : (
        <>
          {posts.length === 0 ? (
            <p>No posts yet. Be the first to write one!</p>
          ) : (
            posts.map((post) => (
              <PostCard
                key={post.id}      // React needs a unique key for each list item
                post={post}
                currentUser={user}
                onDelete={handleDelete}
              />
            ))
          )}

          {/* Pagination controls at the bottom */}
          <Pagination
            currentPage={currentPage}
            totalPages={totalPages}
            onPageChange={setCurrentPage}
          />
        </>
      )}
    </div>
  );
}

export default HomePage;
