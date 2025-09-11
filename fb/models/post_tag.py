from django.db import models
from .tag import Tag
from .post import Post


# Many-to-many between Post and Tag
class PostTag(models.Model):
  post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post_tags")
  tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name="tag_posts")

  class Meta:
      constraints = [
          models.UniqueConstraint(fields=["post", "tag"], name="unique_post_tag")
      ]


