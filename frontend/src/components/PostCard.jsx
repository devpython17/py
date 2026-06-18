import React from 'react';
import { useNavigate } from 'react-router-dom';

function PostCard({ post, currentUser, onDelete }) {
  const navigate = useNavigate();

  // Check if the currently logged-in user is the author of this post
  // Only authors see the Edit/Delete buttons
  const isOwner = currentUser && currentUser.username === post.author_name;

  // Format: "01 Jun 2026"
  const formatDate = (dateStr) => {
    return new Date(dateStr).toLocaleDateString('en-GB', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
    });
  };

  return (
    <div className="post-card">
      <h3>{post.title}</h3>

      {/* Show only first 120 characters of content as a preview */}
      <p className="post-excerpt">
        {post.content.length > 120
          ? post.content.substring(0, 120) + '...'
          : post.content}
      </p>

      <div className="post-meta">
        <span>By {post.author_name} — {formatDate(post.created_at)}</span>

        {/* Only show Edit/Delete if the logged-in user owns this post */}
        {isOwner && (
          <div className="post-actions">
            <button
              className="btn-edit"
              onClick={() => navigate(`/edit/${post.id}`)}
            >
              Edit
            </button>
            <button
              className="btn-delete"
              onClick={() => onDelete(post.id)}
            >
              Delete
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export default PostCard;
