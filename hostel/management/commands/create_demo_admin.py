import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = "Create demo admin user if it does not exist"

    def handle(self, *args, **options):

        username = os.getenv("RENDER_ADMIN_USERNAME")
        email = os.getenv("RENDER_ADMIN_EMAIL")
        password = os.getenv("RENDER_ADMIN_PASSWORD")

        if not all([username, email, password]):
            self.stdout.write("Admin setup skipped: environment variables missing.")
            return

        User = get_user_model()

        if User.objects.filter(username=username).exists():
            self.stdout.write("Admin user already exists.")
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password
        )

        self.stdout.write("Admin user created successfully.")