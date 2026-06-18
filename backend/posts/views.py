from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from .models import Post
from .serializers import PostSerializer, RegisterSerializer, UserSerializer
from .permissions import IsOwnerOrReadOnly


# =============================================================================
# AUTH VIEWS
# =============================================================================

class RegisterView(APIView):
    """
    POST /api/auth/register/
    Anyone can register — no authentication required.
    Returns a token so the user is immediately logged in after registering.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            # get_or_create: find existing token or create a new one
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    """
    POST /api/auth/login/
    Check username and password. If correct, return an auth token.
    The frontend saves this token and sends it with every future request.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        # authenticate() checks username + password against the database
        user = authenticate(username=username, password=password)

        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user': UserSerializer(user).data
            })
        return Response(
            {'error': 'Invalid username or password'},
            status=status.HTTP_401_UNAUTHORIZED
        )


class LogoutView(APIView):
    """
    POST /api/auth/logout/
    Delete the user's token so it can no longer be used.
    Must be logged in to logout.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # Delete the token from the database — it becomes invalid immediately
        request.user.auth_token.delete()
        return Response({'message': 'Logged out successfully'})


# =============================================================================
# POST VIEWS
# =============================================================================

class PostListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/posts/  — List all posts (public, paginated)
    POST /api/posts/  — Create a new post (must be logged in)

    generics.ListCreateAPIView is a DRF shortcut that automatically handles
    both listing and creating without writing repetitive code.
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        # This is called when a new post is being saved.
        # We automatically set the author to whoever is making the request.
        # The user never needs to manually specify who the author is.
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/posts/<id>/  — Read a single post (public)
    PUT    /api/posts/<id>/  — Update a post (must be logged in AND be the author)
    DELETE /api/posts/<id>/  — Delete a post (must be logged in AND be the author)

    generics.RetrieveUpdateDestroyAPIView handles all three operations automatically.
    Our IsOwnerOrReadOnly permission ensures only the author can edit/delete.
    """
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsOwnerOrReadOnly]
