from rest_framework import permissions


# class IsAllowedToTditTaskListElseNone(permissions.BasePermission):
#     """
#     Managers can edit/delete all task lists in the house
#     Members can only edit/delete their own task lists
#     """

#     def has_permission(self, request, view):
#         if request.method in permissions.SAFE_METHODS:
#             return True
#         if not request.user.is_anonymous:
#             return True

#         return False

#     def has_object_permission(self, request, view, obj):
#         return request.user.profile == obj.created_by


class IsAllowedToEditTaskListElseNone(permissions.BasePermission):
    """
    1. Only house manager or members can view a task list
    2. Managers can edit/delete all task lists in the house
    3. Members can only edit/delete their own task lists
    """

    def has_permission(self, request, view):
        """Limit access at the view level"""
        if request.user.is_anonymous:
            return False
        return True  # object-level check will enforce house membership

    def has_object_permission(self, request, view, obj):
        """
        obj: a TaskList instance
        """
        user_profile = request.user.profile
        house = obj.house

        # 1. only manager or member can read
        if not (user_profile == house.manager or user_profile in house.members.all()):
            return False

        if request.method in permissions.SAFE_METHODS:
            return True

        # 2. manager can edid tasklist
        if user_profile == house.manager:
            return True

        # 3. member can only edit their own tasklist
        return obj.created_by == user_profile


class IsAllowedToEditTaskElseNone(permissions.BasePermission):
    """
    1. Only house manager or members can view a task
    2. Managers can edit/delete all tasks in the house
    3. Members can only edit/delete their own tasks
    """

    def has_permission(self, request, view):
        """Limit access at the view level"""
        if request.user.is_anonymous:
            return False
        return True

    def has_object_permission(self, request, view, obj):
        """
        obj: a Taskinstance
        """
        user_profile = request.user.profile
        house = obj.task_list.house
        # 1. only manager or member can read
        # print("house manager: ", house.manager)
        # print("house member: ", house.members.all())
        if not (user_profile == house.manager or user_profile in house.members.all()):
            return False

        if request.method in permissions.SAFE_METHODS:
            return True

        # 2. manager can edit task
        if user_profile == house.manager:

            return True

        # 3. member can only edit their own tasklist
        return obj.created_by == user_profile

    # def has_permission(self, request, view):

    #     if not request.user.is_anonymous:
    #         return request.user.profile.house != None

    #     return False

    # def has_object_permission(self, request, view, obj):
    #     # return request.user.profile in obj.task_list.house.member
    #     return request.user.profile.house == obj.task_list.house


class IsAllowedToEditAttachmentElseNone(permissions.BasePermission):
    def has_permission(self, request, view):

        if not request.user.is_anonymous:
            return request.user.profile.house != None

        return False

    def has_object_permission(self, request, view, obj):

        return request.user.profile.house == obj.task.task_list.house
