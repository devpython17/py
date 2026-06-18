from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post


# --- Serializer for User Registration ---
class RegisterSerializer(serializers.ModelSerializer):
    # write_only=True means password will be accepted as input but NEVER sent back in responses
    # min_length=6 adds basic validation
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        # create_user is Django's built-in method that hashes the password before saving
        # NEVER use User.objects.create() directly — it stores password as plain text!
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
        )
        return user


# --- Serializer for returning User info (safe fields only) ---
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
        # We never include password here — it's safe to return this to the frontend


# --- Serializer for Blog Posts ---
class PostSerializer(serializers.ModelSerializer):
    # author_name reads from the related User object's username field
    # source='author.username' means: go to the author FK, then get .username
    # read_only=True means this field is only for OUTPUT — users can't set it manually
    author_name = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author_name', 'created_at', 'updated_at']
        # These fields are set automatically, not by the user
        read_only_fields = ['author_name', 'created_at', 'updated_at']
