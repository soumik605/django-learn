from django.db import models
import uuid
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from .user import User


# Like (can belong to Post or Comment)
class Like(models.Model):
  like_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes')
  created_at = models.DateTimeField(auto_now_add=True, db_index=True)

  reactable_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
  reactable_id = models.UUIDField()
  reactable = GenericForeignKey("reactable_type", "reactable_id")

  class Meta:
      constraints = [
          models.UniqueConstraint(
              fields=["user", "reactable_type", "reactable_id"],
              name="unique_user_reactable_like"
          )
      ]

