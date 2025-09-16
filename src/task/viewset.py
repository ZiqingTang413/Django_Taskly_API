from rest_framework import viewsets, mixins, status, filters
from .serializers import TaskListSerializer, TaskSerializer, AttachmentSerializer
from django.db import models
from django.utils import timezone
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import TaskList, Task, Attachment
from .permissions import (
    IsAllowedToEditTaskListElseNone,
    IsAllowedToEditTaskElseNone,
    IsAllowedToEditAttachmentElseNone,
)
from house.models import House


class TaskListViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    # mixins.ListModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = [
        IsAllowedToEditTaskListElseNone,
    ]
    queryset = TaskList.objects.all()
    serializer_class = TaskListSerializer

    # def get_queryset(self):
    #     """
    #     Only list tasklists of the house that the user created
    #     """
    #     queryset = super(TaskListViewSet, self).get_queryset()
    #     user_profile = self.request.user.profile
    #     updated_queryset = queryset.filter(created_by=user_profile)
    #     return updated_queryset
    def get_queryset(self):
        """
        Return tasklists that belong to houses where the user is
        either the manager or a member
        """

        user_profile = self.request.user.profile

        # if hasattr(user_profile, "managed_house") and user_profile.managed_house:
        #     print("___123_____")
        #     # user is a manager, show tasklists of the house they manage
        #     return TaskList.objects.filter(house=user_profile.managed_house)
        # elif user_profile.house:
        #     print("___456_____")
        #     # user is a member, show tasklists of the house they belong to
        #     return TaskList.objects.filter(house=user_profile.house)

        # return TaskList.objects.none()
        # 获取用户管理的房子列表（可能是空）
        managed_house_qs = House.objects.filter(manager=user_profile)

        # 获取用户是成员的房子列表（可能是空）
        member_house_qs = House.objects.filter(members=user_profile)

        # 返回这些房子下的所有 tasklists
        return TaskList.objects.filter(house__in=managed_house_qs | member_house_qs)


class TaskViewSet(viewsets.ModelViewSet):
    permission_classes = [
        IsAllowedToEditTaskElseNone,
    ]
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    # flitered by status
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = [
        "name",
        "status",
    ]
    filterset_fields = [
        "status",
    ]

    def get_queryset(self):
        """
        Return tasklists that belong to houses where the user is
        either the manager or a member
        """

        user_profile = self.request.user.profile

        # 获取用户管理的房子列表（可能是空）
        managed_house_qs = House.objects.filter(manager=user_profile)

        # 获取用户是成员的房子列表（可能是空）
        member_house_qs = House.objects.filter(members=user_profile)

        # 返回这些房子下的所有 tasklists
        return Task.objects.filter(
            task_list__house__in=managed_house_qs | member_house_qs
        )

    @action(
        detail=True, methods=["patch"], name="update task status", permission_classes=[]
    )
    def update_task_status(self, request, pk=None):
        try:
            task = self.get_object()
            user_profile = request.user.profile
            new_status = request.data["status"]
            if new_status == "NC":
                if task.status == "C":
                    task.status = "NC"
                    task.completed_on = None
                    task_completed_by = None

                else:
                    return Response(
                        {"detail": "Task is already marked as not complete"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )
            elif new_status == "C":
                if task.status == "NC":
                    task.status = "C"
                    task.completed_on = timezone.now()
                    task.completed_by = user_profile
                else:
                    return Response(
                        {"detail": "Task is already marked as complete"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )
            else:  # provide something outside NC or C
                return Response(
                    {"detail": "Incorrect status provided"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            task.save()
            serialzer = TaskSerializer(instance=task, context={"request": request})
            return Response(serialzer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)},
                status=status.HTTP_400_BAD_REQUEST,
            )


class AttachmentViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    # mixins.ListModelMixin,
    viewsets.GenericViewSet,
):
    permission_classes = [
        IsAllowedToEditAttachmentElseNone,
    ]
    queryset = Attachment.objects.all()
    serializer_class = AttachmentSerializer
