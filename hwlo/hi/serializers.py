from rest_framework import serializers
from .models import *

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email']

class PostSerializer(serializers.ModelSerializer):
    # author_name = serializers.ReadOnlyField(source='author.username')
    # category_data = CategorySerializer(source='category', read_only=True) 

    class Meta:
        model = Post
        fields = ['id', 'category', 'author', 'title', 'content', 'published_at']