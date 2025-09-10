# from django.contrib.auth.models import User
from .models import User, Profile
from rest_framework import viewsets, mixins

from .serializers import UserSerializer, ProfileSerializer

from .permissions import IsUserOwnerOrGetAndPostOnly, IsProfileOwnerOrGetOnly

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


# class ProfileViewSet(viewsets.ModelViewSet):
class ProfileViewSet(
    viewsets.GenericViewSet, mixins.RetrieveModelMixin, mixins.UpdateModelMixin
):
    permission_classes = [
        IsProfileOwnerOrGetOnly,
    ]
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
