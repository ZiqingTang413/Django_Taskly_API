from rest_framework import serializers
from .models import TaskList, Task, Attachment
from house.models import House


class TaskListSerializer(serializers.ModelSerializer):
    house = serializers.HyperlinkedRelatedField(
        queryset=House.objects.all(), many=False, view_name="house-detail"
    )
    created_by = serializers.HyperlinkedRelatedField(
        read_only=True, many=False, view_name="profile-detail"
    )

    class Meta:
        model = TaskList
        fields = [
            "url",
            "id",
            "house",
            "name",
            "description",
            "status",
            "created_on",
            "created_by",
        ]
        read_only_fields = [
            "created_on",
            "status",
        ]  # status of list is updated automaticlly
