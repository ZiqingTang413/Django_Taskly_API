from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "users"

    def ready(self):
        import users.signals

        """By default, Django wont know about your signals.py file.
        Importing it inside ready() makes sure that all signal handlers in users/signals.py are registered"""
