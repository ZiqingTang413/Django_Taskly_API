from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile


class ProfileAdmin(admin.ModelAdmin):
    readonly_fields = (
        "id",
        "user",
    )


admin.site.register(User, UserAdmin)

# Register your models here.
admin.site.register(Profile, ProfileAdmin)
