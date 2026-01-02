from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

User = get_user_model()

class FollowUserView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, username):
        target_user = get_object_or_404(User, username=username)

        if target_user == request.user:
            return Response(
                {'detail':'you cannot follow yourself'},
                status=status.HTTP_400_BAD_REQUEST
            )
        if request.user.following.filter(id=target_user.id).exists():
            request.user.following.remove(target_user)
            message = "Unfollowed"
        else:
            request.user.following.add(target_user)
            message = "Followed"
            
        return Response(
            {"detail": message, "target_user": target_user.username}, 
            status=status.HTTP_200_OK
        )