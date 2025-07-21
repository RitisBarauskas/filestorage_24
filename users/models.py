from django.contrib.auth.models import AbstractUser
from django.db.models import EmailField


class User(AbstractUser):
    email = EmailField(unique=True, verbose_name='Email')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
