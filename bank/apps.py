from django.apps import AppConfig
from django.db.models.signals import post_migrate

class BankConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "bank"

    def ready(self):
        from django.contrib.auth import get_user_model

        def init_user(sender, **kwargs):
            User = get_user_model()
            if not User.objects.exists():
                u = User.objects.create_user(username="player", email="player@example.com", password="player")
                u.money = 10
                u.save()

        post_migrate.connect(init_user, sender=self)
