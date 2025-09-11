from rest_framework import permissions


class IsHouseManagerOrNone(permissions.BasePermission):
    """
    Custom persmission for House Managers to only allow specific privileges
    for editing specific house attributes.
    """

    def has_permission(self, request, view):

        # print("------------")
        # print("safe mathods: ", permissions.SAFE_METHODS)
        # print("request method: ", request.method)
        # print(request.method in permissions.SAFE_METHODS)

        if request.method in permissions.SAFE_METHODS:
            True
        if not request.user.is_anonymous:  # make sure the user is logged in
            return True
        return False

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.profile == obj.manager
