from .models import House
from rest_framework import serializers
from users.models import Profile


class HouseSerializer(serializers.ModelSerializer):
    # members_count = serializers.IntegerField(read_only=True)
    members = serializers.HyperlinkedRelatedField(
        read_only=True, many=True, view_name="profile-detail"
    )
    # members = serializers.SerializerMethodField(read_only=True)
    manager = serializers.HyperlinkedRelatedField(
        many=False, view_name="profile-detail", queryset=Profile.objects.all()
    )
    tasklists = serializers.HyperlinkedRelatedField(
        read_only=True, many=True, view_name="tasklist-detail", source="lists"
    )

    class Meta:
        model = House
        fields = [
            "url",
            "id",
            "image",
            "name",
            "created_on",
            "manager",
            "description",
            # "members_count",
            "members",
            "tasklists",
            "points",
            "completed_tasks_count",
            "notcompleted_tasks_count",
        ]
        read_only_fields = [
            "points",
            "completed_tasks_count",
            "notcompleted_tasks_count",
            # "members_count",
        ]

    # def get_members(self, obj):
    #     return [profile.user.username for profile in obj.members.all()]
