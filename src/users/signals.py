# from django.contrib.auth.models import User
from .models import User
from django.db.models.signals import (
    post_save,
    pre_save,
)  # post_save: after an object is saved
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


# generate username automatically (before) everytime a new user is created
@receiver(pre_save, sender=User)
def set_username(sender, instance, **kwargs):

    if not instance.username:
        username = f"{instance.first_name}_{instance.last_name}".lower()
        counter = 0

        while User.objects.filter(username=username):
            # print("webcwbc")
            counter += 1
            # print("counter: ", counter)
            username = f"{instance.first_name}_{instance.last_name}_{counter}".lower()
        instance.username = username
    if not instance.pk and instance.email.endswith("@trusted.com"):
        instance.is_staff = True
