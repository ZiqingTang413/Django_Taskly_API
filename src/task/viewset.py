from rest_framework import viewsets, mixins
from .serializers import TaskListSerializer

from .models import TaskList, Task, Attachment
from .permissions import IsAllowedToTditTaskListElseNone


class TaskListViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = [
        IsAllowedToTditTaskListElseNone,
    ]
    queryset = TaskList.objects.all()
    serializer_class = TaskListSerializer
