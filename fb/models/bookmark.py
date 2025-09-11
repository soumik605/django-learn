from django.db import models
import uuid
from .user import User
from .post import Post


# Bookmark (only for posts)
class Bookmark(models.Model):
  bookmark_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookmarks')
  post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='bookmarks')
  created_at = models.DateTimeField(auto_now_add=True, db_index=True)

  class Meta:
      constraints = [
          models.UniqueConstraint(fields=["user", "post"], name="unique_post_user_bookmark")
      ]


