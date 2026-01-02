from rest_framework import permissions, viewsets, parsers
from .models import Post
from .serializers import PostSerializer
from rest_framework.decorators import action 
from rest_framework.response import Response
from .permissions import IsOwnerOrReadOnly

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
    @action(detail=False, methods=['get'])
    def feed(self, request):
        following_users = request.user.following.all()
        
        feed_posts = Post.objects.filter(author__in=following_users).order_by('-created_at')
        
        serializer = self.get_serializer(feed_posts, many=True)
        return Response(serializer.data)    