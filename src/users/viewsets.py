# from django.contrib.auth.models import User
from .models import User, Profile
from rest_framework import viewsets

from .serializers import UserSerializer, ProfileSerializer

from .permissions import IsUserOwnerOrGetAndPostOnly

from rest_framework.permissions import IsAuthenticated


class UserViewSet(viewsets.ModelViewSet):
    permission_classes = [
        # IsAuthenticated,
        IsUserOwnerOrGetAndPostOnly,
    ]
    """
    Let DRF know which model objects it should query from the database
    When you call /users/ (GET request), the ViewSet will run User.objects.all() under the hood 
    → serialize it 
    → return JSON of all users.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
