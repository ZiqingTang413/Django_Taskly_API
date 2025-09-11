from django.db import models
import os
import uuid
from django.utils.deconstruct import deconstructible


# Create your models here.
@deconstructible
class GenerateHouseImagePath(object):
    def __init__(self):
        pass

    def __call__(self, instance, filename):
        ext = filename.split(".")[-1]
        path = f"media/houses/{instance.id}/images"
        name = f"main.{ext}"
        return os.path.join(path, name)


house_image_path = GenerateHouseImagePath()


class House(models.Model):
    # make the id generated before house is saved
    id = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )  # primary_key- make this id the actual id for the house table in the db
    name = models.CharField(max_length=120)
    image = models.FileField(upload_to=house_image_path, blank=True, null=True)
    created_on = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    manager = models.OneToOneField(
        "users.Profile",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="managed_house",
    )  # models.SET_NULL - if the related profile is deleted, then house.manager = null
    points = models.IntegerField(default=0)
    completed_tasks_count = models.IntegerField(default=0)
    notcompleted_tasks_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.id} | {self.name}"
