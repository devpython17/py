from django.urls import path
from . import views

urlpatterns = [
    # --- Authentication ---
    # POST /api/auth/register/ → Create a new user account
    path('auth/register/', views.RegisterView.as_view(), name='register'),

    # POST /api/auth/login/ → Login and get a token
    path('auth/login/', views.LoginView.as_view(), name='login'),

    # POST /api/auth/logout/ → Invalidate the token
    path('auth/logout/', views.LogoutView.as_view(), name='logout'),

    # --- Blog Posts ---
    # GET  /api/posts/ → List all posts (paginated)
    # POST /api/posts/ → Create a new post (login required)
    path('posts/', views.PostListCreateView.as_view(), name='post-list-create'),

    # GET    /api/posts/1/ → Get a single post by ID
    # PUT    /api/posts/1/ → Update a post (owner only)
    # DELETE /api/posts/1/ → Delete a post (owner only)
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
]
