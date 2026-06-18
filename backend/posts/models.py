from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    # Title of the blog post — max 200 characters
    title = models.CharField(max_length=200)

    # The full body/content of the post — no character limit
    content = models.TextField()

    # Who wrote this post — links to Django's built-in User model
    # on_delete=CASCADE means: if the user is deleted, their posts are also deleted
    # related_name='posts' means: from a user, you can do user.posts.all()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')

    # Automatically set to the current date/time when the post is first created
    created_at = models.DateTimeField(auto_now_add=True)

    # Automatically updated to current date/time every time the post is saved
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Default ordering: newest posts appear first
        ordering = ['-created_at']

    def __str__(self):
        # This is what shows up in the Django admin panel
        return self.title
