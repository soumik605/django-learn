from django.contrib.auth.models import AbstractUser
from django.db import models

# Custom User model
class User(AbstractUser):
  last_otp = models.IntegerField(blank=True, null=True)
  last_otp_sent_at = models.DateTimeField(blank=True, null=True)


