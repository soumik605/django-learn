from django.db import models
import uuid
from .user import User


# Post model
class Post(models.Model):
  class StatusChoices(models.TextChoices):
      DRAFT = 'Draft'
      PUBLISHED = 'Published'

  post_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
  title = models.CharField(max_length=200, blank=True)
  description = models.TextField(blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True, db_index=True)
  status = models.CharField(
      max_length=15,
      choices=StatusChoices.choices,
      default=StatusChoices.DRAFT,
  )

  def __str__(self):
      return f"{self.user.username} - {self.title or 'Untitled'}"


