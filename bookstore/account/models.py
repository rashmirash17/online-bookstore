from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    contact = models.BigIntegerField(blank=True, null=True)
    city = models.CharField(max_length=30, blank=True)
    delivery_address = models.TextField(blank=True)

    class Meta:
        db_table = 'account'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'.strip() or self.username
