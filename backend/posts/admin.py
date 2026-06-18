from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Columns shown in the admin list view
    list_display = ['title', 'author', 'created_at']
    # Filters on the right side of the admin panel
    list_filter = ['author', 'created_at']
    # Search bar at the top
    search_fields = ['title', 'content']
