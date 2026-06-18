from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission class.

    - Anyone can READ (GET) a post — no login needed.
    - Only the AUTHOR of a post can EDIT or DELETE it.
    - Other logged-in users cannot edit/delete posts they didn't create.
    """

    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS = ('GET', 'HEAD', 'OPTIONS') — these are read-only methods
        # If the request is just reading, allow everyone
        if request.method in permissions.SAFE_METHODS:
            return True

        # For write methods (PUT, PATCH, DELETE), only allow if the user is the author
        return obj.author == request.user
