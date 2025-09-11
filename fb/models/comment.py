from django.db import models
import uuid
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from .user import User

# Comment (can belong to Post or Comment)
class Comment(models.Model):
  comment_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
  text = models.TextField(blank=False, null=False)
  created_at = models.DateTimeField(auto_now_add=True, db_index=True)

  # Generic relation (Post or Comment)
  relatable_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
  relatable_id = models.UUIDField()
  relatable = GenericForeignKey("relatable_type", "relatable_id")

  def __str__(self):
      return f"Comment by {self.user.username}"



