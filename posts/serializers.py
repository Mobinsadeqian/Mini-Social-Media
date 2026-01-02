from .models import Post
from rest_framework import serializers

class PostSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = Post
        fields = ['id', 'author', 'image', 'caption', 'created_at']
        read_only_fields = ['created_at']
        