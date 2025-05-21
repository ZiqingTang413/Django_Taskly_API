# from django.contrib.auth.models import User
from .models import User
from rest_framework import viewsets

from .serializers import UserSerializer

from .permissions import IsUserOwnerOrGetAndPostOnly

from rest_framework.permissions import IsAuthenticated


class UserViewSet(viewsets.ModelViewSet):
    permission_classes = [
        # IsAuthenticated,
        IsUserOwnerOrGetAndPostOnly,
    ]
    queryset = User.objects.all()
    serializer_class = UserSerializer
