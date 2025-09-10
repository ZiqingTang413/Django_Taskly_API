from rest_framework import permissions


class IsUserOwnerOrGetAndPostOnly(permissions.BasePermission):
    """
    Custom Permissions for UserViewSet to only allow user to edit their own User.
    Autenticated User cannot create new user through POST
    Otherwise, Get and Post Only.
    """

    def has_permission(
        self, request, view
    ):  # has_permission is only called on GET and POST request
        if request.method in permissions.SAFE_METHODS:  # GET/HEAD/OPTIONS no post
            return True
        # print(f"request method : {request.method}\n request path: {request.path}")
        if request.method == "POST" and request.user.is_authenticated:
            # print("iuhviuerhv")
            return False
        return True

    # has_object_permission will be called only if has_permission return True
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:  # GET/POST/HEAD/OPTIONS
            return True
        if not request.user.is_anonymous:  # user is authenticated
            return request.user == obj

        return False


class IsProfileOwnerOrGetOnly(permissions.BasePermission):
    """
    All User: cannot create new profile through POST
    Authenticaed User: can modify their own Profile
    Unauthenticaed User: read only
    """

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:  # GET/HEAD/OPTIONS no post
            return True
        if request.method == "POST":  # no user can create new profile
            print("vyudsbvuin")
            return False
        return True

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:  # GET/POST/HEAD/OPTIONS
            return True
        if not request.user.is_anonymous:  # user is authenticated
            return request.user.profile == obj

        return False
